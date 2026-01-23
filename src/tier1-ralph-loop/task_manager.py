"""
Task Manager - JSON-based task state management

This module handles all task CRUD operations using a JSON file as the persistence layer.
Tasks have states: pending → in_progress → completed | failed

Why JSON over plain text?
- Structured data (status, attempts, results)
- Easy to extend (add fields without breaking)
- Machine-readable (other tools can inspect)
"""

import json
import os
from datetime import datetime
from dataclasses import dataclass, asdict
from typing import Optional
from enum import Enum


class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class Task:
    """A single task with full metadata."""
    id: str
    description: str
    status: str = "pending"
    attempts: int = 0
    max_attempts: int = 3
    result: Optional[str] = None
    error: Optional[str] = None
    created_at: Optional[str] = None
    completed_at: Optional[str] = None

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        return cls(**data)


class TaskManager:
    """
    Manages a JSON file containing tasks.

    File format (tasks.json):
    {
        "tasks": [
            {"id": "1", "description": "...", "status": "pending", ...},
            {"id": "2", "description": "...", "status": "completed", ...}
        ],
        "metadata": {
            "created": "2026-01-19T...",
            "last_updated": "2026-01-19T..."
        }
    }
    """

    def __init__(self, filepath: str = "tasks.json"):
        self.filepath = filepath
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Create empty task file if it doesn't exist or is empty."""
        needs_init = False

        if not os.path.exists(self.filepath):
            needs_init = True
        else:
            # Check if file is empty or invalid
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
        """Load the task file."""
        with open(self.filepath, "r") as f:
            return json.load(f)

    def _save(self, data: dict) -> None:
        """Save the task file."""
        # Ensure metadata exists (handles malformed JSON files)
        if "metadata" not in data:
            data["metadata"] = {"created": datetime.now().isoformat()}
        data["metadata"]["last_updated"] = datetime.now().isoformat()
        with open(self.filepath, "w") as f:
            json.dump(data, f, indent=2)

    def add_task(self, description: str, task_id: Optional[str] = None) -> Task:
        """Add a new task to the queue."""
        data = self._load()

        # Generate ID if not provided
        if task_id is None:
            existing_ids = [int(t["id"]) for t in data["tasks"] if t["id"].isdigit()]
            task_id = str(max(existing_ids, default=0) + 1)

        task = Task(
            id=task_id,
            description=description,
            created_at=datetime.now().isoformat()
        )
        data["tasks"].append(task.to_dict())
        self._save(data)
        return task

    def get_next_pending(self) -> Optional[Task]:
        """Get the next pending task (FIFO)."""
        data = self._load()
        for task_data in data["tasks"]:
            if task_data["status"] == TaskStatus.PENDING.value:
                return Task.from_dict(task_data)
        return None

    def get_task(self, task_id: str) -> Optional[Task]:
        """Get a specific task by ID."""
        data = self._load()
        for task_data in data["tasks"]:
            if task_data["id"] == task_id:
                return Task.from_dict(task_data)
        return None

    def update_task(self, task: Task) -> None:
        """Update a task in the file."""
        data = self._load()
        for i, task_data in enumerate(data["tasks"]):
            if task_data["id"] == task.id:
                data["tasks"][i] = task.to_dict()
                break
        self._save(data)

    def mark_in_progress(self, task_id: str) -> Task:
        """Mark a task as in progress and increment attempts."""
        task = self.get_task(task_id)
        if task:
            task.status = TaskStatus.IN_PROGRESS.value
            task.attempts += 1
            self.update_task(task)
        return task

    def mark_completed(self, task_id: str, result: str) -> Task:
        """Mark a task as successfully completed."""
        task = self.get_task(task_id)
        if task:
            task.status = TaskStatus.COMPLETED.value
            task.result = result
            task.completed_at = datetime.now().isoformat()
            self.update_task(task)
        return task

    def mark_failed(self, task_id: str, error: str) -> Task:
        """Mark a task as failed."""
        task = self.get_task(task_id)
        if task:
            task.status = TaskStatus.FAILED.value
            task.error = error
            task.completed_at = datetime.now().isoformat()
            self.update_task(task)
        return task

    def reset_to_pending(self, task_id: str) -> Task:
        """Reset a task back to pending (for retry)."""
        task = self.get_task(task_id)
        if task:
            task.status = TaskStatus.PENDING.value
            self.update_task(task)
        return task

    def get_stats(self) -> dict:
        """Get task statistics."""
        data = self._load()
        stats = {"pending": 0, "in_progress": 0, "completed": 0, "failed": 0, "unknown": 0, "total": 0}
        for task_data in data["tasks"]:
            status = task_data.get("status", "unknown")
            if status in stats:
                stats[status] += 1
            else:
                stats["unknown"] += 1
            stats["total"] += 1
        return stats

    def all_done(self) -> bool:
        """Check if all tasks are completed or failed (none pending)."""
        stats = self.get_stats()
        return stats["pending"] == 0 and stats["in_progress"] == 0
