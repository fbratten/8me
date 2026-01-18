"""
Tests for the Ralph Workflow task store.
"""

import os
import tempfile
import pytest
from ..server import TaskStore, Task, TaskStatus


@pytest.fixture
def temp_store():
    """Create a temporary task store for testing."""
    # Create a unique temp file path (don't create the file yet)
    filepath = tempfile.mktemp(suffix='.json')

    store = TaskStore(filepath)
    yield store

    # Cleanup
    if os.path.exists(filepath):
        os.remove(filepath)


class TestTaskStore:
    """Tests for TaskStore operations."""

    def test_add_task(self, temp_store):
        """Test adding a task."""
        task = temp_store.add_task("Test task")

        assert task.id == "1"
        assert task.description == "Test task"
        assert task.status == TaskStatus.PENDING
        assert task.attempts == 0

    def test_add_multiple_tasks(self, temp_store):
        """Test adding multiple tasks generates sequential IDs."""
        task1 = temp_store.add_task("First task")
        task2 = temp_store.add_task("Second task")
        task3 = temp_store.add_task("Third task")

        assert task1.id == "1"
        assert task2.id == "2"
        assert task3.id == "3"

    def test_get_task(self, temp_store):
        """Test retrieving a task by ID."""
        temp_store.add_task("Test task")

        task = temp_store.get_task("1")
        assert task is not None
        assert task.description == "Test task"

    def test_get_nonexistent_task(self, temp_store):
        """Test retrieving a nonexistent task returns None."""
        task = temp_store.get_task("999")
        assert task is None

    def test_update_task(self, temp_store):
        """Test updating a task."""
        task = temp_store.add_task("Test task")
        task.status = TaskStatus.IN_PROGRESS
        task.attempts = 1
        temp_store.update_task(task)

        updated = temp_store.get_task("1")
        assert updated.status == TaskStatus.IN_PROGRESS
        assert updated.attempts == 1

    def test_get_next_pending(self, temp_store):
        """Test getting next pending task."""
        temp_store.add_task("First")
        temp_store.add_task("Second")

        next_task = temp_store.get_next_pending()
        assert next_task.id == "1"

        # Mark first as completed
        next_task.status = TaskStatus.COMPLETED
        temp_store.update_task(next_task)

        next_task = temp_store.get_next_pending()
        assert next_task.id == "2"

    def test_get_next_pending_empty(self, temp_store):
        """Test getting next pending when none exist."""
        task = temp_store.add_task("Only task")
        task.status = TaskStatus.COMPLETED
        temp_store.update_task(task)

        next_task = temp_store.get_next_pending()
        assert next_task is None

    def test_get_current(self, temp_store):
        """Test getting current in-progress task."""
        task = temp_store.add_task("Test task")
        assert temp_store.get_current() is None

        task.status = TaskStatus.IN_PROGRESS
        temp_store.update_task(task)

        current = temp_store.get_current()
        assert current is not None
        assert current.id == "1"

    def test_get_stats(self, temp_store):
        """Test getting task statistics."""
        task1 = temp_store.add_task("Task 1")
        task2 = temp_store.add_task("Task 2")
        task3 = temp_store.add_task("Task 3")

        task1.status = TaskStatus.COMPLETED
        task2.status = TaskStatus.FAILED
        temp_store.update_task(task1)
        temp_store.update_task(task2)

        stats = temp_store.get_stats()
        assert stats["total"] == 3
        assert stats["pending"] == 1
        assert stats["completed"] == 1
        assert stats["failed"] == 1
        assert stats["in_progress"] == 0


class TestTaskStatusTransitions:
    """Tests for task status transitions."""

    def test_pending_to_in_progress(self, temp_store):
        """Test starting a task."""
        task = temp_store.add_task("Test")
        assert task.status == TaskStatus.PENDING

        task.status = TaskStatus.IN_PROGRESS
        task.attempts += 1
        temp_store.update_task(task)

        updated = temp_store.get_task("1")
        assert updated.status == TaskStatus.IN_PROGRESS
        assert updated.attempts == 1

    def test_in_progress_to_completed(self, temp_store):
        """Test completing a task."""
        task = temp_store.add_task("Test")
        task.status = TaskStatus.IN_PROGRESS
        temp_store.update_task(task)

        task.status = TaskStatus.COMPLETED
        task.result = "Done!"
        temp_store.update_task(task)

        updated = temp_store.get_task("1")
        assert updated.status == TaskStatus.COMPLETED
        assert updated.result == "Done!"

    def test_in_progress_to_failed(self, temp_store):
        """Test failing a task."""
        task = temp_store.add_task("Test")
        task.status = TaskStatus.IN_PROGRESS
        temp_store.update_task(task)

        task.status = TaskStatus.FAILED
        task.error = "Something went wrong"
        temp_store.update_task(task)

        updated = temp_store.get_task("1")
        assert updated.status == TaskStatus.FAILED
        assert updated.error == "Something went wrong"

    def test_failed_to_pending_retry(self, temp_store):
        """Test resetting a failed task for retry."""
        task = temp_store.add_task("Test")
        task.status = TaskStatus.FAILED
        task.error = "First attempt failed"
        temp_store.update_task(task)

        task.status = TaskStatus.PENDING
        task.error = None
        temp_store.update_task(task)

        updated = temp_store.get_task("1")
        assert updated.status == TaskStatus.PENDING
        assert updated.error is None
