"""
MCP Server Ralph Workflow - Tier 3

A Model Context Protocol server implementing the Ralph Wiggum autonomous loop.

Usage:
    # Run directly
    python -m mcp_server_ralph_workflow

    # Or via entry point after install
    ralph-mcp

Resources:
    task://queue     - List of all tasks
    task://current   - Currently executing task
    task://stats     - Task statistics

Tools:
    add_task         - Add a new task
    start_task       - Begin working on a task
    complete_task    - Mark task as done
    fail_task        - Mark task as failed
    reset_task       - Reset failed task
    get_next_task    - Get next pending task
    clear_completed  - Remove completed tasks
"""

try:
    from .server import mcp, get_store, Task, TaskStatus, TaskStore
except ImportError:
    # Handle case when running tests directly (not as installed package)
    from server import mcp, get_store, Task, TaskStatus, TaskStore

__version__ = "1.0.0"
__all__ = ["mcp", "get_store", "Task", "TaskStatus", "TaskStore", "main"]


def main():
    """Entry point for the MCP server."""
    mcp.run()
