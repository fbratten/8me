# Ralph Workflow MCP Server 🔄

> A Model Context Protocol server implementing the Ralph Wiggum autonomous loop methodology.

## What Is This?

This is a **full MCP server** that provides task queue management for autonomous AI workflows. It exposes resources (data) and tools (actions) via the Model Context Protocol, making it compatible with any MCP-enabled client.

*For the AI nerds:* This loop-until-done pattern was the common approach before sophisticated orchestration frameworks. Sometimes the old ways persist because they work.

## Quick Start

### Installation

```bash
# Install from source
cd src/tier3-mcp-server
pip install -e .

# Or install with dev dependencies
pip install -e ".[dev]"
```

### Running the Server

```bash
# Direct execution
python -m mcp_server_ralph_workflow

# Or via entry point
ralph-mcp
```

### Configure in Claude Code

Add to your `.mcp.json`:

```json
{
  "mcpServers": {
    "ralph-workflow": {
      "command": "python",
      "args": ["-m", "mcp_server_ralph_workflow"],
      "cwd": "/path/to/tier3-mcp-server"
    }
  }
}
```

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    RALPH MCP SERVER                             │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                    RESOURCES                             │   │
│  │  task://queue    - All tasks with status                │   │
│  │  task://current  - Currently executing task             │   │
│  │  task://stats    - Task statistics                      │   │
│  └─────────────────────────────────────────────────────────┘   │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                      TOOLS                               │   │
│  │  add_task()       - Add new task to queue               │   │
│  │  start_task()     - Begin working on task               │   │
│  │  complete_task()  - Mark task completed                 │   │
│  │  fail_task()      - Mark task failed                    │   │
│  │  reset_task()     - Reset failed task                   │   │
│  │  get_next_task()  - Get next pending task               │   │
│  │  clear_completed()- Remove completed tasks              │   │
│  └─────────────────────────────────────────────────────────┘   │
│                              │                                  │
│                              ▼                                  │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                   ralph-tasks.json                       │   │
│  │  {                                                       │   │
│  │    "tasks": [...],                                       │   │
│  │    "metadata": {...}                                     │   │
│  │  }                                                       │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

## Resources

### `task://queue`
Returns all tasks with their status:
```
# Task Queue

⏳ **1**: Write unit tests
   Status: pending | Attempts: 0/3

✅ **2**: Fix authentication bug
   Status: completed | Attempts: 1/3
   Result: Fixed null check in auth.py...
```

### `task://current`
Returns the currently executing task (if any):
```
# Current Task

**ID**: 1
**Description**: Write unit tests
**Status**: in_progress
**Attempts**: 1/3
**Started**: 2026-01-19T12:00:00
```

### `task://stats`
Returns queue statistics:
```
# Task Statistics

- **Total**: 5
- **Pending**: 2
- **In Progress**: 1
- **Completed**: 2
- **Failed**: 0

Progress: 2/5 tasks complete
```

## Tools

### `add_task(description)`
Add a new task to the queue.
```
→ add_task("Write documentation for API")
← ✓ Added task #3: Write documentation for API
```

### `start_task(task_id)`
Mark a task as in_progress.
```
→ start_task("1")
← 🔄 Started task #1: Write unit tests (attempt 1/3)
```

### `complete_task(task_id, result)`
Mark a task as completed with result.
```
→ complete_task("1", "Created 15 test cases, all passing")
← ✅ Completed task #1: Write unit tests
```

### `fail_task(task_id, error, retryable=True)`
Mark a task as failed.
```
→ fail_task("1", "Test framework not installed", retryable=True)
← ⚠️ Task #1 failed: Test framework not installed. Will retry (attempt 1/3)
```

### `reset_task(task_id)`
Reset a failed task to pending.
```
→ reset_task("1")
← 🔄 Reset task #1 to pending
```

### `get_next_task()`
Get the next pending task.
```
→ get_next_task()
← 📋 Next task:
   **ID**: 2
   **Description**: Fix authentication bug
   **Attempts**: 0/3
```

### `clear_completed()`
Remove all completed tasks.
```
→ clear_completed()
← 🧹 Removed 3 completed task(s)
```

## Task File Format

Tasks are stored in `ralph-tasks.json`:

```json
{
  "tasks": [
    {
      "id": "1",
      "description": "Write unit tests",
      "status": "pending",
      "attempts": 0,
      "max_attempts": 3,
      "result": null,
      "error": null,
      "created_at": "2026-01-19T00:00:00",
      "updated_at": "2026-01-19T00:00:00",
      "completed_at": null
    }
  ],
  "metadata": {
    "created": "2026-01-19T00:00:00",
    "last_updated": "2026-01-19T00:00:00"
  }
}
```

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `RALPH_TASK_FILE` | `ralph-tasks.json` | Path to task file |

## Comparison with Other Tiers

| Feature | Tier 0 | Tier 1 | Tier 2 | Tier 3 (This) |
|---------|--------|--------|--------|---------------|
| Interface | Python CLI | Python CLI | Skill | MCP Server |
| Protocol | None | None | None | MCP |
| Resources | N/A | N/A | N/A | ✅ task://* |
| Tools | N/A | N/A | N/A | ✅ 7 tools |
| Portable | Script | Package | Skill folder | Any MCP client |

## The Philosophy

```
Success = Imperfect AI × Persistent Loop × External Verification
```

The MCP server provides the infrastructure - resources for state, tools for actions. The loop logic lives in the client (orchestrator) that consumes this server.

## Testing

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/
```

## Files in This Package

```
tier3-mcp-server/
├── server.py           # Main MCP server implementation
├── __init__.py         # Package exports
├── __main__.py         # Entry point for python -m
├── pyproject.toml      # Package configuration
├── README.md           # This file
└── tests/
    ├── __init__.py
    └── test_task_store.py
```

---

*Part of the [8me](https://github.com/fbratten/8me) autonomous loop toolkit & Adaptivearts.ai™ initiative*
