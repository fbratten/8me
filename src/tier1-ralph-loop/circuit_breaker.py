"""
Circuit Breaker - Safety mechanisms to prevent infinite loops

The Ralph philosophy embraces retry, but not infinitely.
This module provides guardrails to stop the loop when things go wrong.

Three main protections:
1. Iteration limit - Hard cap on total loop iterations
2. Error similarity detection - Stop if same error repeats
3. Output hash tracking - Detect when we're producing identical results
"""

from dataclasses import dataclass, field
from typing import Optional
from collections import deque
import hashlib


@dataclass
class CircuitBreakerConfig:
    """Configuration for the circuit breaker."""
    max_iterations: int = 50           # Total loop iterations allowed
    max_task_attempts: int = 3         # Max retries per individual task
    error_history_size: int = 5        # How many errors to remember
    similarity_threshold: int = 3      # How many similar errors before tripping
    output_history_size: int = 5       # How many output hashes to track
    duplicate_output_threshold: int = 2  # How many identical outputs before tripping


@dataclass
class CircuitBreakerState:
    """Tracks the current state of the circuit breaker."""
    iterations: int = 0
    errors: list = field(default_factory=list)
    output_hashes: deque = field(default_factory=lambda: deque(maxlen=5))
    tripped: bool = False
    trip_reason: Optional[str] = None


class CircuitBreaker:
    """
    Circuit breaker for the Ralph Loop.

    Usage:
        breaker = CircuitBreaker()

        while not breaker.is_tripped():
            breaker.record_iteration()

            result = do_task()

            if result.failed:
                if breaker.record_error(result.error):
                    break  # Too many similar errors
            else:
                breaker.record_output(result.output)
                if breaker.check_output_repetition():
                    break  # Producing identical output

        if breaker.is_tripped():
            print(f"Circuit tripped: {breaker.trip_reason}")
    """

    def __init__(self, config: Optional[CircuitBreakerConfig] = None):
        self.config = config or CircuitBreakerConfig()
        self.state = CircuitBreakerState(
            output_hashes=deque(maxlen=self.config.output_history_size)
        )

    def is_tripped(self) -> bool:
        """Check if the circuit breaker has been tripped."""
        return self.state.tripped

    @property
    def trip_reason(self) -> Optional[str]:
        """Why was the circuit breaker tripped?"""
        return self.state.trip_reason

    def record_iteration(self) -> bool:
        """
        Record a loop iteration. Returns True if we should stop.
        """
        self.state.iterations += 1

        if self.state.iterations >= self.config.max_iterations:
            self._trip(f"Max iterations reached ({self.config.max_iterations})")
            return True

        return False

    def record_error(self, error: str) -> bool:
        """
        Record an error. Returns True if we should stop due to error pattern.
        """
        self.state.errors.append(error)

        # Keep only recent errors
        if len(self.state.errors) > self.config.error_history_size:
            self.state.errors = self.state.errors[-self.config.error_history_size:]

        # Check for repeated similar errors
        if self._count_similar_errors(error) >= self.config.similarity_threshold:
            self._trip(f"Repeated similar error: {error[:100]}...")
            return True

        return False

    def record_output(self, output: str) -> None:
        """Record an output hash for repetition detection."""
        output_hash = self._hash_output(output)
        self.state.output_hashes.append(output_hash)

    def check_output_repetition(self) -> bool:
        """Check if we're producing identical outputs."""
        if len(self.state.output_hashes) < 2:
            return False

        # Count occurrences of the latest hash
        latest_hash = self.state.output_hashes[-1]
        count = sum(1 for h in self.state.output_hashes if h == latest_hash)

        if count >= self.config.duplicate_output_threshold:
            self._trip(f"Producing identical output ({count} times)")
            return True

        return False

    def can_retry_task(self, current_attempts: int) -> bool:
        """Check if a task can be retried given current attempt count."""
        return current_attempts < self.config.max_task_attempts

    def reset(self) -> None:
        """Reset the circuit breaker state."""
        self.state = CircuitBreakerState(
            output_hashes=deque(maxlen=self.config.output_history_size)
        )

    def get_stats(self) -> dict:
        """Get current circuit breaker statistics."""
        return {
            "iterations": self.state.iterations,
            "max_iterations": self.config.max_iterations,
            "error_count": len(self.state.errors),
            "output_hashes_tracked": len(self.state.output_hashes),
            "tripped": self.state.tripped,
            "trip_reason": self.state.trip_reason
        }

    # ─────────────────────────────────────────────────────────────────
    # Private methods
    # ─────────────────────────────────────────────────────────────────

    def _trip(self, reason: str) -> None:
        """Trip the circuit breaker."""
        self.state.tripped = True
        self.state.trip_reason = reason

    def _hash_output(self, output: str) -> str:
        """Create a hash of the output for comparison."""
        return hashlib.md5(output.encode()).hexdigest()[:16]

    def _count_similar_errors(self, error: str) -> int:
        """
        Count how many recent errors are similar to this one.

        Simple approach: check if the first 50 chars match.
        A real system might use fuzzy matching or error categorization.
        """
        error_prefix = error[:50].lower()
        count = 0
        for prev_error in self.state.errors:
            if prev_error[:50].lower() == error_prefix:
                count += 1
        return count


# ============================================================================
# QUICK TEST
# ============================================================================

if __name__ == "__main__":
    print("Testing CircuitBreaker...")

    # Test 1: Iteration limit
    breaker = CircuitBreaker(CircuitBreakerConfig(max_iterations=5))
    for i in range(10):
        if breaker.record_iteration():
            print(f"  Iteration limit hit at {i+1}")
            break
    assert breaker.is_tripped()
    print(f"  Trip reason: {breaker.trip_reason}")

    # Test 2: Repeated errors
    breaker = CircuitBreaker(CircuitBreakerConfig(similarity_threshold=3))
    for i in range(5):
        if breaker.record_error("API rate limit exceeded"):
            print(f"  Error threshold hit at error #{i+1}")
            break
    assert breaker.is_tripped()
    print(f"  Trip reason: {breaker.trip_reason}")

    # Test 3: Duplicate output
    breaker = CircuitBreaker(CircuitBreakerConfig(duplicate_output_threshold=2))
    breaker.record_output("Same thing")
    breaker.record_output("Same thing")
    if breaker.check_output_repetition():
        print("  Duplicate output detected")
    assert breaker.is_tripped()
    print(f"  Trip reason: {breaker.trip_reason}")

    print("\nAll tests passed.")
