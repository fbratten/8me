"""
Ralph Workflow MCP Server - Tier 3

A Model Context Protocol server implementing the Ralph Wiggum autonomous loop.
Provides resources and tools for task queue management.

Resources:
    task://queue     - List of all tasks with status
    task://current   - Currently executing task (if any)
    task://stats     - Task statistics

Tools:
    add_task         - Add a new task to the queue
    start_task       - Mark a task as in_progress
    complete_task    - Mark a task as completed with result
    fail_task        - Mark a task as failed with error
    reset_task       - Reset a failed task to pending
    get_next_task    - Get the next pending task

For the AI nerds: This loop-until-done pattern was the common approach before
sophisticated orchestration frameworks. Sometimes the old ways persist because they work.
"""

import json
import os
from datetime import datetime
from typing import Optional, List
from dataclasses import dataclass, asdict, field
from enum import Enum

from mcp.server.fastmcp import FastMCP

# Initialize the MCP server
mcp = FastMCP("ralph-workflow")


# ============================================================================
# DATA MODELS
# ============================================================================

class TaskStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class Task:
    """A single task in the queue."""
    id: str
    description: str
    status: TaskStatus = TaskStatus.PENDING
    attempts: int = 0
    max_attempts: int = 3
    result: Optional[str] = None
    error: Optional[str] = None
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = field(default_factory=lambda: datetime.now().isoformat())
    completed_at: Optional[str] = None

    def to_dict(self) -> dict:
        d = asdict(self)
        d["status"] = self.status.value
        return d

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        data = data.copy()
        data["status"] = TaskStatus(data["status"])
        return cls(**data)


# ============================================================================
# TASK STORAGE
# ============================================================================

class TaskStore:
    """
    JSON-based task storage.

    File format:
    {
        "tasks": [...],
        "metadata": {
            "created": "...",
            "last_updated": "..."
        }
    }
    """

    def __init__(self, filepath: str = "ralph-tasks.json"):
        self.filepath = filepath
        self._ensure_file()

    def _ensure_file(self) -> None:
        """Create task file if it doesn't exist or is empty."""
        needs_init = False

        if not os.path.exists(self.filepath):
            needs_init = True
        else:
            # Check if file is empty
            try:
                with open(self.filepath, "r") as f:
                    content = f.read().strip()
                    if not content:
                        needs_init = True
            except Exception:
                needs_init = True

        if needs_init:
            self._save({
                "tasks": [],
                "metadata": {
                    "created": datetime.now().isoformat(),
                    "last_updated": datetime.now().isoformat()
                }
            })

    def _load(self) -> dict:
        """Load task data from file."""
        with open(self.filepath, "r") as f:
            return json.load(f)

    def _save(self, data: dict) -> None:
        """Save task data to file."""
        data.setdefault("metadata", {})
        data["metadata"]["last_updated"] = datetime.now().isoformat()
        with open(self.filepath, "w") as f:
            json.dump(data, f, indent=2)

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks."""
        data = self._load()
        return [Task.from_dict(t) for t in data["tasks"]]

    def get_task(self, task_id: str) -> Optional[Task]:
        """Get a specific task by ID."""
        for task in self.get_all_tasks():
            if task.id == task_id:
                return task
        return None

    def add_task(self, description: str, task_id: Optional[str] = None) -> Task:
        """Add a new task."""
        data = self._load()

        # Generate ID if not provided
        if task_id is None:
            existing_ids = [int(t["id"]) for t in data["tasks"] if t["id"].isdigit()]
            task_id = str(max(existing_ids, default=0) + 1)

        task = Task(id=task_id, description=description)
        data["tasks"].append(task.to_dict())
        self._save(data)
        return task

    def update_task(self, task: Task) -> None:
        """Update an existing task."""
        task.updated_at = datetime.now().isoformat()
        data = self._load()
        for i, t in enumerate(data["tasks"]):
            if t["id"] == task.id:
                data["tasks"][i] = task.to_dict()
                break
        self._save(data)

    def get_next_pending(self) -> Optional[Task]:
        """Get the next pending task (FIFO)."""
        for task in self.get_all_tasks():
            if task.status == TaskStatus.PENDING:
                return task
        return None

    def get_current(self) -> Optional[Task]:
        """Get the currently in-progress task."""
        for task in self.get_all_tasks():
            if task.status == TaskStatus.IN_PROGRESS:
                return task
        return None

    def get_stats(self) -> dict:
        """Get task statistics."""
        tasks = self.get_all_tasks()
        stats = {
            "total": len(tasks),
            "pending": 0,
            "in_progress": 0,
            "completed": 0,
            "failed": 0,
            "unknown": 0
        }
        for task in tasks:
            status = task.status.value if task.status else "unknown"
            if status in stats:
                stats[status] += 1
            else:
                stats["unknown"] += 1
        return stats


# Global task store instance
_store: Optional[TaskStore] = None


def get_store() -> TaskStore:
    """Get or create the task store."""
    global _store
    if _store is None:
        # Use environment variable for task file path, or default
        filepath = os.environ.get("RALPH_TASK_FILE", "ralph-tasks.json")
        _store = TaskStore(filepath)
    return _store


# ============================================================================
# MCP RESOURCES
# ============================================================================

@mcp.resource("task://queue")
def get_task_queue() -> str:
    """
    Get the full task queue.

    Returns all tasks with their current status, ordered by ID.
    """
    store = get_store()
    tasks = store.get_all_tasks()

    if not tasks:
        return "No tasks in queue."

    lines = ["# Task Queue\n"]
    for task in tasks:
        status_icon = {
            TaskStatus.PENDING: "⏳",
            TaskStatus.IN_PROGRESS: "🔄",
            TaskStatus.COMPLETED: "✅",
            TaskStatus.FAILED: "❌"
        }.get(task.status, "?")

        lines.append(f"{status_icon} **{task.id}**: {task.description}")
        lines.append(f"   Status: {task.status.value} | Attempts: {task.attempts}/{task.max_attempts}")

        if task.result:
            lines.append(f"   Result: {task.result[:100]}...")
        if task.error:
            lines.append(f"   Error: {task.error[:100]}...")
        lines.append("")

    return "\n".join(lines)


@mcp.resource("task://current")
def get_current_task() -> str:
    """
    Get the currently executing task.

    Returns details of the task marked as in_progress, or indicates none active.
    """
    store = get_store()
    task = store.get_current()

    if task is None:
        return "No task currently in progress."

    return f"""# Current Task

**ID**: {task.id}
**Description**: {task.description}
**Status**: {task.status.value}
**Attempts**: {task.attempts}/{task.max_attempts}
**Started**: {task.updated_at}
"""


@mcp.resource("task://stats")
def get_task_stats() -> str:
    """
    Get task queue statistics.

    Returns counts of tasks by status.
    """
    store = get_store()
    stats = store.get_stats()

    return f"""# Task Statistics

- **Total**: {stats['total']}
- **Pending**: {stats['pending']}
- **In Progress**: {stats['in_progress']}
- **Completed**: {stats['completed']}
- **Failed**: {stats['failed']}

Progress: {stats['completed']}/{stats['total']} tasks complete
"""


# ============================================================================
# MCP TOOLS
# ============================================================================

@mcp.tool()
def add_task(description: str) -> str:
    """
    Add a new task to the queue.

    Args:
        description: What needs to be done

    Returns:
        Confirmation with task ID
    """
    store = get_store()
    task = store.add_task(description)
    return f"✓ Added task #{task.id}: {task.description}"


@mcp.tool()
def start_task(task_id: str) -> str:
    """
    Mark a task as in_progress and increment attempt counter.

    Args:
        task_id: ID of the task to start

    Returns:
        Task details or error message
    """
    store = get_store()
    task = store.get_task(task_id)

    if task is None:
        return f"❌ Task {task_id} not found"

    if task.status == TaskStatus.IN_PROGRESS:
        return f"⚠️ Task {task_id} is already in progress"

    if task.status == TaskStatus.COMPLETED:
        return f"⚠️ Task {task_id} is already completed"

    task.status = TaskStatus.IN_PROGRESS
    task.attempts += 1
    store.update_task(task)

    return f"🔄 Started task #{task.id}: {task.description} (attempt {task.attempts}/{task.max_attempts})"


@mcp.tool()
def complete_task(task_id: str, result: str) -> str:
    """
    Mark a task as successfully completed.

    Args:
        task_id: ID of the task to complete
        result: The result or output of the task

    Returns:
        Confirmation or error message
    """
    store = get_store()
    task = store.get_task(task_id)

    if task is None:
        return f"❌ Task {task_id} not found"

    task.status = TaskStatus.COMPLETED
    task.result = result
    task.completed_at = datetime.now().isoformat()
    store.update_task(task)

    return f"✅ Completed task #{task.id}: {task.description}"


@mcp.tool()
def fail_task(task_id: str, error: str, retryable: bool = True) -> str:
    """
    Mark a task as failed.

    Args:
        task_id: ID of the task that failed
        error: Description of what went wrong
        retryable: Whether to reset to pending for retry (if attempts remain)

    Returns:
        Status message
    """
    store = get_store()
    task = store.get_task(task_id)

    if task is None:
        return f"❌ Task {task_id} not found"

    task.error = error

    # Check if we can retry
    if retryable and task.attempts < task.max_attempts:
        task.status = TaskStatus.PENDING
        store.update_task(task)
        return f"⚠️ Task #{task.id} failed: {error}. Will retry (attempt {task.attempts}/{task.max_attempts})"
    else:
        task.status = TaskStatus.FAILED
        task.completed_at = datetime.now().isoformat()
        store.update_task(task)
        return f"❌ Task #{task.id} failed permanently: {error}"


@mcp.tool()
def reset_task(task_id: str) -> str:
    """
    Reset a failed task back to pending for retry.

    Args:
        task_id: ID of the task to reset

    Returns:
        Confirmation or error message
    """
    store = get_store()
    task = store.get_task(task_id)

    if task is None:
        return f"❌ Task {task_id} not found"

    if task.status not in [TaskStatus.FAILED, TaskStatus.IN_PROGRESS]:
        return f"⚠️ Task {task_id} is {task.status.value}, not failed"

    task.status = TaskStatus.PENDING
    task.error = None
    store.update_task(task)

    return f"🔄 Reset task #{task.id} to pending"


@mcp.tool()
def get_next_task() -> str:
    """
    Get the next pending task from the queue.

    Returns:
        Task details or message if queue is empty
    """
    store = get_store()
    task = store.get_next_pending()

    if task is None:
        stats = store.get_stats()
        if stats["total"] == 0:
            return "📭 No tasks in queue. Use add_task to add some!"
        elif stats["in_progress"] > 0 or stats["failed"] > 0:
            return f"⚠️ No pending tasks. ({stats['in_progress']} in progress, {stats['failed']} failed, {stats['completed']} completed)"
        else:
            return f"✅ All tasks complete! ({stats['completed']}/{stats['total']} done)"

    return f"""📋 Next task:

**ID**: {task.id}
**Description**: {task.description}
**Attempts**: {task.attempts}/{task.max_attempts}

Use start_task("{task.id}") to begin working on it.
"""


@mcp.tool()
def clear_completed() -> str:
    """
    Remove all completed tasks from the queue.

    Returns:
        Number of tasks removed
    """
    store = get_store()
    data = store._load()

    original_count = len(data["tasks"])
    data["tasks"] = [t for t in data["tasks"] if t["status"] != TaskStatus.COMPLETED.value]
    removed = original_count - len(data["tasks"])

    store._save(data)

    return f"🧹 Removed {removed} completed task(s)"


# ============================================================================
# ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    # Run the server
    mcp.run()
