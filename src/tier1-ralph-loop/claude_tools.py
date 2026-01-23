"""
Claude Tools - Tool calling integration for the Ralph Loop

This module defines the tools that Claude can use to interact with the task system.
Instead of just getting text responses, we let Claude use structured tools to:
- Report task completion with verification data
- Signal when a task needs retry
- Request clarification

Why tool calling?
- Structured output beats parsing free-form text
- Claude can signal success/failure explicitly
- We get metadata (confidence, verification notes) for free
"""

from dataclasses import dataclass
from typing import Optional, Literal, List, Union
import anthropic
import json


# ============================================================================
# TOOL DEFINITIONS
# ============================================================================
# These are the tools Claude can use when executing a task.
# We keep them minimal - just what's needed for the loop.

RALPH_TOOLS = [
    {
        "name": "complete_task",
        "description": "Mark the current task as successfully completed. Use this when you've fulfilled the task requirements.",
        "input_schema": {
            "type": "object",
            "properties": {
                "result": {
                    "type": "string",
                    "description": "The result or output of completing the task"
                },
                "confidence": {
                    "type": "number",
                    "description": "Your confidence level (0.0 to 1.0) that the task is properly completed",
                    "minimum": 0.0,
                    "maximum": 1.0
                },
                "verification_notes": {
                    "type": "string",
                    "description": "Brief notes on how you verified the task was completed correctly"
                }
            },
            "required": ["result", "confidence"]
        }
    },
    {
        "name": "fail_task",
        "description": "Mark the current task as failed. Use this when you cannot complete the task.",
        "input_schema": {
            "type": "object",
            "properties": {
                "reason": {
                    "type": "string",
                    "description": "Why the task could not be completed"
                },
                "retryable": {
                    "type": "boolean",
                    "description": "Whether this task might succeed on retry with different approach"
                },
                "suggestion": {
                    "type": "string",
                    "description": "Suggestion for how to modify or retry the task"
                }
            },
            "required": ["reason", "retryable"]
        }
    },
    {
        "name": "request_clarification",
        "description": "Request clarification about the task before attempting it.",
        "input_schema": {
            "type": "object",
            "properties": {
                "question": {
                    "type": "string",
                    "description": "What clarification is needed"
                },
                "options": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Possible interpretations or options, if applicable"
                }
            },
            "required": ["question"]
        }
    }
]


# ============================================================================
# RESPONSE TYPES
# ============================================================================

@dataclass
class TaskCompletion:
    """Result when Claude successfully completes a task."""
    result: str
    confidence: float
    verification_notes: Optional[str] = None


@dataclass
class TaskFailure:
    """Result when Claude fails to complete a task."""
    reason: str
    retryable: bool
    suggestion: Optional[str] = None


@dataclass
class ClarificationRequest:
    """Result when Claude needs more information."""
    question: str
    options: Optional[List[str]] = None


# Union type for all possible outcomes
TaskOutcome = Union[TaskCompletion, TaskFailure, ClarificationRequest]


# ============================================================================
# CLAUDE CLIENT
# ============================================================================

class ClaudeTaskExecutor:
    """
    Executes tasks using Claude with tool calling.

    The flow:
    1. Send task to Claude with available tools
    2. Claude either uses a tool or responds with text
    3. If tool used, parse into structured outcome
    4. If text only, treat as completion with medium confidence
    """

    def __init__(self, model: str = "claude-sonnet-4-20250514"):
        self.client = anthropic.Anthropic()
        self.model = model

    def execute_task(self, task_description: str, context: Optional[str] = None) -> TaskOutcome:
        """
        Execute a task and return structured outcome.

        Args:
            task_description: What needs to be done
            context: Optional additional context (previous attempts, etc.)

        Returns:
            TaskCompletion, TaskFailure, or ClarificationRequest
        """
        # Build the prompt
        system_prompt = """You are a task executor in an autonomous loop system.
Your job is to complete tasks and report results using the provided tools.

IMPORTANT: Always use one of the provided tools to report your outcome:
- complete_task: When you've successfully done what was asked
- fail_task: When you cannot complete the task
- request_clarification: When the task is ambiguous

Be honest about your confidence level. If you're unsure, say so."""

        user_message = f"Please complete this task:\n\n{task_description}"
        if context:
            user_message += f"\n\nAdditional context:\n{context}"

        # Call Claude with tools
        response = self.client.messages.create(
            model=self.model,
            max_tokens=2048,
            system=system_prompt,
            tools=RALPH_TOOLS,
            messages=[{"role": "user", "content": user_message}]
        )

        # Parse the response
        return self._parse_response(response)

    def _parse_response(self, response) -> TaskOutcome:
        """Parse Claude's response into a structured outcome."""

        # Check for tool use
        for block in response.content:
            if block.type == "tool_use":
                return self._parse_tool_use(block)

        # No tool use - extract text and treat as completion
        text_content = ""
        for block in response.content:
            if hasattr(block, "text"):
                text_content += block.text

        # Default to medium confidence if no tool was used
        return TaskCompletion(
            result=text_content or "Task completed (no detailed response)",
            confidence=0.5,
            verification_notes="Claude did not use structured tools - confidence estimated"
        )

    def _parse_tool_use(self, tool_block) -> TaskOutcome:
        """Parse a tool use block into the appropriate outcome type."""

        name = tool_block.name
        args = tool_block.input

        if name == "complete_task":
            return TaskCompletion(
                result=args["result"],
                confidence=args["confidence"],
                verification_notes=args.get("verification_notes")
            )

        elif name == "fail_task":
            return TaskFailure(
                reason=args["reason"],
                retryable=args["retryable"],
                suggestion=args.get("suggestion")
            )

        elif name == "request_clarification":
            return ClarificationRequest(
                question=args["question"],
                options=args.get("options")
            )

        else:
            # Unknown tool - treat as failure
            return TaskFailure(
                reason=f"Unknown tool used: {name}",
                retryable=True,
                suggestion="This might be a bug in the executor"
            )


# ============================================================================
# VERIFICATION
# ============================================================================

def verify_completion(completion: TaskCompletion, min_confidence: float = 0.7) -> bool:
    """
    Simple verification: is the confidence high enough?

    In a real system, you might:
    - Run tests
    - Check file changes
    - Call another LLM for review

    For now, we just check confidence threshold.
    """
    return completion.confidence >= min_confidence


# ============================================================================
# QUICK TEST
# ============================================================================

if __name__ == "__main__":
    # Quick sanity check
    print("Testing ClaudeTaskExecutor...")

    executor = ClaudeTaskExecutor()
    outcome = executor.execute_task("Write a one-line haiku about code.")

    print(f"\nOutcome type: {type(outcome).__name__}")

    if isinstance(outcome, TaskCompletion):
        print(f"Result: {outcome.result}")
        print(f"Confidence: {outcome.confidence}")
        print(f"Verified: {verify_completion(outcome)}")
    elif isinstance(outcome, TaskFailure):
        print(f"Failed: {outcome.reason}")
        print(f"Retryable: {outcome.retryable}")
    elif isinstance(outcome, ClarificationRequest):
        print(f"Needs clarification: {outcome.question}")
