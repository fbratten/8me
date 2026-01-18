"""
Ralph Loop - MVP 1: Autonomous Task Execution with Verification

A complete implementation of the Ralph Wiggum methodology:
- JSON-based task state management
- Tool calling for structured Claude responses
- Confidence-based verification
- Circuit breaker for safety
- Proper retry logic

Usage:
    from ralph_loop import RalphLoop

    loop = RalphLoop("tasks.json")
    loop.run()
"""

from .task_manager import TaskManager, Task, TaskStatus
from .claude_tools import (
    ClaudeTaskExecutor,
    TaskCompletion,
    TaskFailure,
    ClarificationRequest,
    verify_completion,
    RALPH_TOOLS
)
from .circuit_breaker import CircuitBreaker, CircuitBreakerConfig
from .ralph_loop import RalphLoop

__all__ = [
    "RalphLoop",
    "TaskManager",
    "Task",
    "TaskStatus",
    "ClaudeTaskExecutor",
    "TaskCompletion",
    "TaskFailure",
    "ClarificationRequest",
    "verify_completion",
    "RALPH_TOOLS",
    "CircuitBreaker",
    "CircuitBreakerConfig",
]

__version__ = "1.0.0"
