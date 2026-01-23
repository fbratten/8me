#!/usr/bin/env python3
"""
Ralph Orchestrator Client - Tier 4

A "mundane" orchestrator that demonstrates the basic pattern:
1. Get tasks from a source (MCP server or local file)
2. Execute tasks with Claude
3. Verify results
4. Mark complete or retry
5. Loop until done or circuit trips

This is intentionally simple - no fancy frameworks, just the core loop.

Usage:
    python orchestrator.py                       # Use default tasks.json
    python orchestrator.py --tasks my-tasks.json # Use custom file
    python orchestrator.py --add "Write a poem"  # Add and run
"""

import argparse
import json
import os
import sys
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional

try:
    import anthropic
except ImportError:
    print("Please install anthropic: pip install anthropic")
    sys.exit(1)


# ============================================================================
# CONSTANTS
# ============================================================================

DEFAULT_MAX_ATTEMPTS = 3  # Default retry limit for new tasks


# ============================================================================
# CONFIGURATION
# ============================================================================

@dataclass
class OrchestratorConfig:
    """Configuration for the orchestrator.

    Note: Per-task retry limits (max_attempts) are stored with each task
    in the JSON file, not here. This allows different tasks to have
    different retry budgets.
    """
    max_iterations: int = 50
    min_confidence: float = 0.7
    model: str = "claude-sonnet-4-20250514"
    verbose: bool = True


# ============================================================================
# TASK INTERFACE
# ============================================================================

class TaskStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class Task:
    """A task to be executed."""
    id: str
    description: str
    status: TaskStatus = TaskStatus.PENDING
    attempts: int = 0
    max_attempts: int = DEFAULT_MAX_ATTEMPTS
    result: Optional[str] = None
    error: Optional[str] = None


class TaskSource(ABC):
    """Abstract interface for task sources."""

    @abstractmethod
    def get_next(self) -> Optional[Task]:
        """Get the next pending task."""
        pass

    @abstractmethod
    def start(self, task_id: str) -> None:
        """Mark task as in progress."""
        pass

    @abstractmethod
    def complete(self, task_id: str, result: str) -> None:
        """Mark task as completed."""
        pass

    @abstractmethod
    def fail(self, task_id: str, error: str, retryable: bool = True) -> None:
        """Mark task as failed."""
        pass

    @abstractmethod
    def get_stats(self) -> dict:
        """Get task statistics."""
        pass

    @abstractmethod
    def add(self, description: str) -> Task:
        """Add a new task."""
        pass


# ============================================================================
# JSON FILE TASK SOURCE
# ============================================================================

class JsonTaskSource(TaskSource):
    """Task source using a JSON file."""

    def __init__(self, filepath: str = "tasks.json"):
        self.filepath = filepath
        self._ensure_file()

    def _ensure_file(self) -> None:
        if not os.path.exists(self.filepath):
            self._save({"tasks": [], "metadata": {"created": datetime.now().isoformat()}})

    def _load(self) -> dict:
        with open(self.filepath) as f:
            return json.load(f)

    def _save(self, data: dict) -> None:
        data.setdefault("metadata", {})
        data["metadata"]["last_updated"] = datetime.now().isoformat()
        with open(self.filepath, "w") as f:
            json.dump(data, f, indent=2)

    def _get_task(self, task_id: str) -> Optional[dict]:
        data = self._load()
        for t in data["tasks"]:
            if t["id"] == task_id:
                return t
        return None

    def get_next(self) -> Optional[Task]:
        data = self._load()
        for t in data["tasks"]:
            if t["status"] == TaskStatus.PENDING.value:
                return Task(
                    id=t["id"],
                    description=t["description"],
                    status=TaskStatus(t["status"]),
                    attempts=t.get("attempts", 0),
                    max_attempts=t.get("max_attempts", DEFAULT_MAX_ATTEMPTS),
                    result=t.get("result"),
                    error=t.get("error")
                )
        return None

    def start(self, task_id: str) -> None:
        data = self._load()
        for t in data["tasks"]:
            if t["id"] == task_id:
                t["status"] = TaskStatus.IN_PROGRESS.value
                t["attempts"] = t.get("attempts", 0) + 1
                t["updated_at"] = datetime.now().isoformat()
                break
        self._save(data)

    def complete(self, task_id: str, result: str) -> None:
        data = self._load()
        for t in data["tasks"]:
            if t["id"] == task_id:
                t["status"] = TaskStatus.COMPLETED.value
                t["result"] = result
                t["completed_at"] = datetime.now().isoformat()
                break
        self._save(data)

    def fail(self, task_id: str, error: str, retryable: bool = True) -> None:
        data = self._load()
        for t in data["tasks"]:
            if t["id"] == task_id:
                t["error"] = error
                if retryable and t.get("attempts", 0) < t.get("max_attempts", DEFAULT_MAX_ATTEMPTS):
                    t["status"] = TaskStatus.PENDING.value
                else:
                    t["status"] = TaskStatus.FAILED.value
                    t["completed_at"] = datetime.now().isoformat()
                break
        self._save(data)

    def get_stats(self) -> dict:
        data = self._load()
        stats = {"total": 0, "pending": 0, "in_progress": 0, "completed": 0, "failed": 0, "unknown": 0}
        for t in data["tasks"]:
            stats["total"] += 1
            status = t.get("status", "unknown")
            if status in stats:
                stats[status] += 1
            else:
                stats["unknown"] += 1
        return stats

    def add(self, description: str) -> Task:
        data = self._load()
        existing_ids = [int(t["id"]) for t in data["tasks"] if t["id"].isdigit()]
        new_id = str(max(existing_ids, default=0) + 1)
        now = datetime.now().isoformat()
        task_data = {
            "id": new_id,
            "description": description,
            "status": TaskStatus.PENDING.value,
            "attempts": 0,
            "max_attempts": DEFAULT_MAX_ATTEMPTS,
            "created_at": now,
            "updated_at": now
        }
        data["tasks"].append(task_data)
        self._save(data)
        return Task(id=new_id, description=description)


# ============================================================================
# EXECUTOR
# ============================================================================

@dataclass
class ExecutionResult:
    """Result of task execution."""
    success: bool
    result: Optional[str] = None
    confidence: float = 0.0
    error: Optional[str] = None
    retryable: bool = True


class ClaudeExecutor:
    """Executes tasks using Claude."""

    def __init__(self, model: str = "claude-sonnet-4-20250514"):
        self.client = anthropic.Anthropic()
        self.model = model

        # Define tools for structured responses
        self.tools = [
            {
                "name": "submit_result",
                "description": "Submit the completed result of the task",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "result": {
                            "type": "string",
                            "description": "The completed result"
                        },
                        "confidence": {
                            "type": "number",
                            "minimum": 0,
                            "maximum": 1,
                            "description": "Confidence in the result (0-1)"
                        },
                        "notes": {
                            "type": "string",
                            "description": "Optional notes about the result"
                        }
                    },
                    "required": ["result", "confidence"]
                }
            },
            {
                "name": "report_failure",
                "description": "Report that the task cannot be completed",
                "input_schema": {
                    "type": "object",
                    "properties": {
                        "reason": {
                            "type": "string",
                            "description": "Why the task cannot be completed"
                        },
                        "retryable": {
                            "type": "boolean",
                            "description": "Whether the task might succeed on retry"
                        }
                    },
                    "required": ["reason"]
                }
            }
        ]

    def execute(self, task: Task, context: Optional[str] = None) -> ExecutionResult:
        """Execute a task and return the result."""

        # Build the prompt
        system = """You are a task execution agent. Complete the given task and use the appropriate tool:
- submit_result: When you have completed the task
- report_failure: When you cannot complete the task

Be concise but thorough. Include confidence based on how well you believe you completed the task."""

        user_message = f"Task: {task.description}"
        if context:
            user_message += f"\n\nContext: {context}"
        if task.attempts > 0:
            user_message += f"\n\nThis is attempt {task.attempts + 1}."
            if task.error:
                user_message += f" Previous error: {task.error}"

        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=2048,
                system=system,
                tools=self.tools,
                messages=[{"role": "user", "content": user_message}]
            )

            # Process response
            for block in response.content:
                if block.type == "tool_use":
                    if block.name == "submit_result":
                        return ExecutionResult(
                            success=True,
                            result=block.input.get("result", ""),
                            confidence=block.input.get("confidence", 0.5),
                            retryable=True
                        )
                    elif block.name == "report_failure":
                        return ExecutionResult(
                            success=False,
                            error=block.input.get("reason", "Unknown error"),
                            retryable=block.input.get("retryable", True)
                        )

            # No tool use - extract text response
            text_content = ""
            for block in response.content:
                if hasattr(block, "text"):
                    text_content += block.text

            if text_content:
                return ExecutionResult(
                    success=True,
                    result=text_content,
                    confidence=0.5,  # Lower confidence for non-tool response
                    retryable=True
                )

            return ExecutionResult(
                success=False,
                error="No valid response from model",
                retryable=True
            )

        except Exception as e:
            return ExecutionResult(
                success=False,
                error=str(e),
                retryable=True
            )


# ============================================================================
# CIRCUIT BREAKER
# ============================================================================

class CircuitBreaker:
    """Safety mechanism to prevent infinite loops."""

    def __init__(self, max_iterations: int = 50, max_consecutive_failures: int = 5):
        self.max_iterations = max_iterations
        self.max_consecutive_failures = max_consecutive_failures
        self.iterations = 0
        self.consecutive_failures = 0
        self.tripped = False
        self.trip_reason: Optional[str] = None

    def record_iteration(self) -> bool:
        """Record an iteration. Returns True if limit reached."""
        self.iterations += 1
        if self.iterations >= self.max_iterations:
            self.trip("Iteration limit reached")
            return True
        return False

    def record_success(self) -> None:
        """Record a successful task completion."""
        self.consecutive_failures = 0

    def record_failure(self) -> bool:
        """Record a failure. Returns True if limit reached."""
        self.consecutive_failures += 1
        if self.consecutive_failures >= self.max_consecutive_failures:
            self.trip("Too many consecutive failures")
            return True
        return False

    def trip(self, reason: str) -> None:
        """Trip the circuit breaker."""
        self.tripped = True
        self.trip_reason = reason

    def is_tripped(self) -> bool:
        """Check if circuit is tripped."""
        return self.tripped


# ============================================================================
# ORCHESTRATOR
# ============================================================================

class Orchestrator:
    """
    The main orchestration loop.

    Flow:
    1. Get next task from source
    2. Execute with Claude
    3. Verify result (check confidence)
    4. Mark complete or retry
    5. Repeat until done or circuit trips
    """

    def __init__(
        self,
        source: TaskSource,
        config: OrchestratorConfig
    ):
        self.source = source
        self.config = config
        self.executor = ClaudeExecutor(config.model)
        self.breaker = CircuitBreaker(
            max_iterations=config.max_iterations,
            max_consecutive_failures=5
        )

    def run(self) -> bool:
        """
        Run the orchestration loop.

        Returns True if all tasks completed successfully.
        """
        self._log("=" * 60)
        self._log("🔄 RALPH ORCHESTRATOR STARTING")
        self._log("=" * 60)
        self._print_stats()

        while not self.breaker.is_tripped():
            # Check iteration limit
            if self.breaker.record_iteration():
                self._log(f"\n⚠️  Circuit breaker: {self.breaker.trip_reason}")
                break

            # Get next task
            task = self.source.get_next()
            if task is None:
                stats = self.source.get_stats()
                if stats["failed"] > 0 or stats["in_progress"] > 0:
                    self._log(f"\n⚠️  NO PENDING TASKS - {stats['failed']} failed, {stats['in_progress']} in progress")
                    return False
                self._log("\n✅ ALL TASKS COMPLETE!")
                return True

            # Execute task
            self._execute_task(task)
            self._print_stats()

        if self.breaker.is_tripped():
            self._log(f"\n🛑 LOOP STOPPED: {self.breaker.trip_reason}")
            return False

        return True

    def _execute_task(self, task: Task) -> None:
        """Execute a single task."""
        self._log(f"\n📋 Task {task.id}: {task.description}")
        self._log(f"   Attempt {task.attempts + 1}/{task.max_attempts}")

        # Mark in progress
        self.source.start(task.id)

        # Build context for retries
        context = None
        if task.attempts > 0 and task.error:
            context = f"Previous attempt failed: {task.error}"

        # Execute
        result = self.executor.execute(task, context)

        # Handle result
        if result.success:
            self._log(f"   ✓ Result: {result.result[:80]}..." if len(result.result or "") > 80 else f"   ✓ Result: {result.result}")
            self._log(f"   📊 Confidence: {result.confidence:.1%}")

            # Check confidence threshold
            if result.confidence >= self.config.min_confidence:
                self.source.complete(task.id, result.result or "")
                self.breaker.record_success()
                self._log(f"   ✅ Task {task.id} COMPLETE")
            else:
                self._log(f"   ⚠️  Confidence too low ({result.confidence:.1%} < {self.config.min_confidence:.1%})")
                self.source.fail(task.id, "Confidence below threshold", retryable=True)
                self.breaker.record_failure()
        else:
            self._log(f"   ❌ Failed: {result.error}")
            self.source.fail(task.id, result.error or "Unknown error", retryable=result.retryable)
            self.breaker.record_failure()

    def _print_stats(self) -> None:
        """Print current statistics."""
        stats = self.source.get_stats()
        self._log(f"\n   📈 Stats: {stats['completed']}/{stats['total']} done, "
                  f"{stats['pending']} pending, {stats['failed']} failed")
        self._log(f"   🔄 Iterations: {self.breaker.iterations}/{self.breaker.max_iterations}")

    def _log(self, message: str) -> None:
        """Print message if verbose."""
        if self.config.verbose:
            print(message)


# ============================================================================
# CLI
# ============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="Ralph Orchestrator - Mundane but effective task processing"
    )
    parser.add_argument(
        "--tasks", "-t",
        default="tasks.json",
        help="Path to tasks JSON file"
    )
    parser.add_argument(
        "--add", "-a",
        help="Add a task before running"
    )
    parser.add_argument(
        "--max-iterations", "-m",
        type=int,
        default=50,
        help="Maximum iterations"
    )
    parser.add_argument(
        "--confidence", "-c",
        type=float,
        default=0.7,
        help="Minimum confidence threshold"
    )
    parser.add_argument(
        "--quiet", "-q",
        action="store_true",
        help="Suppress output"
    )
    parser.add_argument(
        "--stats", "-s",
        action="store_true",
        help="Show stats only"
    )

    args = parser.parse_args()

    # Create task source
    source = JsonTaskSource(args.tasks)

    # Add task if specified
    if args.add:
        task = source.add(args.add)
        print(f"Added task {task.id}: {task.description}")

    # Stats only
    if args.stats:
        stats = source.get_stats()
        print(f"Total: {stats['total']}")
        print(f"Pending: {stats['pending']}")
        print(f"In Progress: {stats['in_progress']}")
        print(f"Completed: {stats['completed']}")
        print(f"Failed: {stats['failed']}")
        return 0

    # Create config
    config = OrchestratorConfig(
        max_iterations=args.max_iterations,
        min_confidence=args.confidence,
        verbose=not args.quiet
    )

    # Run orchestrator
    orchestrator = Orchestrator(source, config)
    success = orchestrator.run()

    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
