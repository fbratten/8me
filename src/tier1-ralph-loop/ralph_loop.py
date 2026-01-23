#!/usr/bin/env python3
"""
Ralph Loop - MVP 1: Full autonomous loop with verification and retry

This is the "real" Ralph loop - it has everything Tier 0 lacked:
- JSON-based task state management
- Tool calling for structured responses
- Confidence-based verification
- Circuit breaker for safety
- Proper retry logic with attempt tracking

Usage:
    python ralph_loop.py                    # Use default tasks.json
    python ralph_loop.py --tasks my.json    # Use custom task file
    python ralph_loop.py --add "Do X"       # Add a task and run

The Loop Philosophy:
    Success = Imperfect AI × Persistent Loop × External Verification
"""

import argparse
import sys
from typing import Optional

from task_manager import TaskManager, Task, TaskStatus
from claude_tools import (
    ClaudeTaskExecutor,
    TaskCompletion,
    TaskFailure,
    ClarificationRequest,
    verify_completion
)
from circuit_breaker import CircuitBreaker, CircuitBreakerConfig


# ============================================================================
# CONFIGURATION
# ============================================================================

DEFAULT_CONFIG = CircuitBreakerConfig(
    max_iterations=50,
    max_task_attempts=3,
    error_history_size=5,
    similarity_threshold=3,
    output_history_size=5,
    duplicate_output_threshold=2
)

MIN_CONFIDENCE_THRESHOLD = 0.7  # Tasks below this confidence are retried


# ============================================================================
# MAIN LOOP
# ============================================================================

class RalphLoop:
    """
    The Ralph Loop orchestrator.

    Flow:
    1. Get next pending task
    2. Mark it in progress
    3. Execute with Claude (using tools)
    4. Check outcome:
       - Completion: Verify confidence, mark complete or retry
       - Failure: Check if retryable, mark failed or retry
       - Clarification: Mark failed (for now - could extend)
    5. Loop until all done or circuit trips
    """

    def __init__(
        self,
        task_file: str = "tasks.json",
        config: Optional[CircuitBreakerConfig] = None,
        min_confidence: float = MIN_CONFIDENCE_THRESHOLD,
        verbose: bool = True
    ):
        self.task_manager = TaskManager(task_file)
        self.executor = ClaudeTaskExecutor()
        self.breaker = CircuitBreaker(config or DEFAULT_CONFIG)
        self.min_confidence = min_confidence
        self.verbose = verbose

    def run(self) -> bool:
        """
        Run the loop until completion or circuit trip.

        Returns:
            True if all tasks completed successfully
            False if stopped early (circuit trip, unrecoverable failure)
        """
        self._log("=" * 60)
        self._log("🔄 RALPH LOOP STARTING")
        self._log("=" * 60)
        self._print_stats()

        while not self.breaker.is_tripped():
            # Check iteration limit
            if self.breaker.record_iteration():
                self._log("\n⚠️  Circuit breaker: iteration limit reached")
                break

            # Get next task
            task = self.task_manager.get_next_pending()
            if task is None:
                stats = self.task_manager.get_stats()
                if stats["failed"] > 0 or stats["in_progress"] > 0:
                    self._log(f"\n⚠️  NO PENDING TASKS - {stats['failed']} failed, {stats['in_progress']} in progress")
                    return False
                self._log("\n✅ ALL TASKS COMPLETE!")
                return True

            # Execute the task
            success = self._execute_task(task)

            if not success and not self.breaker.can_retry_task(task.attempts):
                # Task failed and can't retry - mark as failed
                self.task_manager.mark_failed(task.id, "Max attempts exceeded")
                self._log(f"   ❌ Task {task.id} failed permanently after {task.attempts} attempts")

            self._print_stats()

        # Loop exited early
        if self.breaker.is_tripped():
            self._log(f"\n🛑 LOOP STOPPED: {self.breaker.trip_reason}")
            return False

        return self.task_manager.all_done()

    def _execute_task(self, task: Task) -> bool:
        """
        Execute a single task. Returns True if completed successfully.
        """
        self._log(f"\n📋 Task {task.id}: {task.description}")
        self._log(f"   Attempt {task.attempts + 1}/{self.breaker.config.max_task_attempts}")

        # Mark in progress (increments attempt counter)
        self.task_manager.mark_in_progress(task.id)

        # Build context for retry
        context = None
        if task.attempts > 1:
            context = f"Previous attempt failed. This is attempt {task.attempts}."
            if task.error:
                context += f" Previous error: {task.error}"

        # Execute with Claude
        try:
            outcome = self.executor.execute_task(task.description, context)
        except Exception as e:
            error_msg = str(e)
            self._log(f"   ❌ Execution error: {error_msg}")
            self.breaker.record_error(error_msg)
            task.error = error_msg
            self.task_manager.update_task(task)
            return False

        # Handle the outcome
        return self._handle_outcome(task, outcome)

    def _handle_outcome(self, task: Task, outcome) -> bool:
        """Handle the task outcome based on type."""

        if isinstance(outcome, TaskCompletion):
            return self._handle_completion(task, outcome)

        elif isinstance(outcome, TaskFailure):
            return self._handle_failure(task, outcome)

        elif isinstance(outcome, ClarificationRequest):
            return self._handle_clarification(task, outcome)

        else:
            self._log(f"   ⚠️  Unknown outcome type: {type(outcome)}")
            return False

    def _handle_completion(self, task: Task, completion: TaskCompletion) -> bool:
        """Handle a task completion."""
        self._log(f"   ✓ Result: {completion.result[:100]}...")
        self._log(f"   📊 Confidence: {completion.confidence:.1%}")

        if completion.verification_notes:
            self._log(f"   📝 Notes: {completion.verification_notes}")

        # Check confidence threshold
        if verify_completion(completion, self.min_confidence):
            self.task_manager.mark_completed(task.id, completion.result)
            self._log(f"   ✅ Task {task.id} COMPLETE")
            self.breaker.record_output(completion.result)
            return True
        else:
            self._log(f"   ⚠️  Confidence too low ({completion.confidence:.1%} < {self.min_confidence:.1%})")
            self._log(f"   🔄 Will retry...")
            # Reset to pending for retry
            self.task_manager.reset_to_pending(task.id)
            return False

    def _handle_failure(self, task: Task, failure: TaskFailure) -> bool:
        """Handle a task failure."""
        self._log(f"   ❌ Failed: {failure.reason}")

        if failure.suggestion:
            self._log(f"   💡 Suggestion: {failure.suggestion}")

        self.breaker.record_error(failure.reason)

        if failure.retryable:
            self._log("   🔄 Marked as retryable")
            self.task_manager.reset_to_pending(task.id)
        else:
            self.task_manager.mark_failed(task.id, failure.reason)
            self._log(f"   ❌ Task {task.id} marked FAILED (not retryable)")

        return False

    def _handle_clarification(self, task: Task, clarification: ClarificationRequest) -> bool:
        """Handle a clarification request."""
        self._log(f"   ❓ Clarification needed: {clarification.question}")

        if clarification.options:
            self._log(f"   Options: {', '.join(clarification.options)}")

        # For MVP 1, we treat clarification requests as failures
        # A more advanced system could pause and ask the user
        self.task_manager.mark_failed(
            task.id,
            f"Needs clarification: {clarification.question}"
        )
        return False

    def _print_stats(self) -> None:
        """Print current statistics."""
        stats = self.task_manager.get_stats()
        breaker_stats = self.breaker.get_stats()

        self._log(f"\n   📈 Stats: {stats['completed']}/{stats['total']} done, "
                  f"{stats['pending']} pending, {stats['failed']} failed")
        self._log(f"   🔄 Iterations: {breaker_stats['iterations']}/{breaker_stats['max_iterations']}")

    def _log(self, message: str) -> None:
        """Print a message if verbose mode is on."""
        if self.verbose:
            print(message)


# ============================================================================
# CLI INTERFACE
# ============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="Ralph Loop - Autonomous task execution with verification"
    )
    parser.add_argument(
        "--tasks", "-t",
        default="tasks.json",
        help="Path to tasks JSON file (default: tasks.json)"
    )
    parser.add_argument(
        "--add", "-a",
        help="Add a task and run the loop"
    )
    parser.add_argument(
        "--max-iterations", "-m",
        type=int,
        default=50,
        help="Maximum loop iterations (default: 50)"
    )
    parser.add_argument(
        "--confidence", "-c",
        type=float,
        default=0.7,
        help="Minimum confidence threshold (default: 0.7)"
    )
    parser.add_argument(
        "--quiet", "-q",
        action="store_true",
        help="Suppress verbose output"
    )
    parser.add_argument(
        "--stats-only", "-s",
        action="store_true",
        help="Just print stats, don't run"
    )

    args = parser.parse_args()

    # Configure
    config = CircuitBreakerConfig(
        max_iterations=args.max_iterations,
        max_task_attempts=3
    )

    # Create loop
    loop = RalphLoop(
        task_file=args.tasks,
        config=config,
        min_confidence=args.confidence,
        verbose=not args.quiet
    )

    # Add task if specified
    if args.add:
        task = loop.task_manager.add_task(args.add)
        print(f"Added task {task.id}: {task.description}")

    # Stats only mode
    if args.stats_only:
        stats = loop.task_manager.get_stats()
        print(f"Total: {stats['total']}")
        print(f"Pending: {stats['pending']}")
        print(f"In Progress: {stats['in_progress']}")
        print(f"Completed: {stats['completed']}")
        print(f"Failed: {stats['failed']}")
        return 0

    # Run the loop
    success = loop.run()
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
