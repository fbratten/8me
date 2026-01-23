# Ralph Orchestrator Client - Tier 4

A "mundane" orchestrator that demonstrates the core autonomous loop pattern.

> "Sometimes the old ways persist because they work."

## Philosophy

This orchestrator is intentionally simple. No fancy frameworks, no complex abstractions - just the essential loop:

```
while tasks_remain and not circuit_tripped:
    task = get_next_task()
    result = execute(task)
    if verify(result):
        mark_complete(task)
    else:
        retry_or_fail(task)
```

## Features

- **Task Source Abstraction**: Pluggable backends (JSON file, or extend for MCP)
- **Claude Execution**: Uses tool calling for structured responses
- **Confidence Verification**: Only accepts results above threshold
- **Circuit Breaker**: Prevents infinite loops
- **Retry Logic**: Automatic retry with context from previous attempts

## Installation

```bash
cd src/tier4-orchestrator-client
pip install anthropic
```

## Usage

### Basic Usage

```bash
# Run with default tasks.json
python orchestrator.py

# Add a task and run
python orchestrator.py --add "Write a haiku about loops"

# Use custom task file
python orchestrator.py --tasks my-tasks.json

# Just show stats
python orchestrator.py --stats
```

### Options

```
--tasks, -t         Task file path (default: tasks.json)
--add, -a           Add a task before running
--max-iterations, -m Maximum loop iterations (default: 50)
--confidence, -c    Minimum confidence threshold (default: 0.7)
--quiet, -q         Suppress verbose output
--stats, -s         Show stats only, don't run
```

### Example Session

```bash
$ python orchestrator.py --add "Explain recursion in one sentence"
Added task 1: Explain recursion in one sentence

============================================================
🔄 RALPH ORCHESTRATOR STARTING
============================================================

   📈 Stats: 0/1 done, 1 pending, 0 failed
   🔄 Iterations: 0/50

📋 Task 1: Explain recursion in one sentence
   Attempt 1/3
   ✓ Result: Recursion is when a function calls itself...
   📊 Confidence: 95.0%
   ✅ Task 1 COMPLETE

   📈 Stats: 1/1 done, 0 pending, 0 failed
   🔄 Iterations: 1/50

✅ ALL TASKS COMPLETE!
```

## Task File Format

```json
{
  "tasks": [
    {
      "id": "1",
      "description": "Write a haiku",
      "status": "pending",
      "attempts": 0,
      "max_attempts": 3
    }
  ],
  "metadata": {
    "created": "2026-01-19T00:00:00Z",
    "last_updated": "2026-01-19T00:00:00Z"
  }
}
```

### Required Task Fields

Each task **must** have these fields:
- `id` - Unique identifier (string)
- `description` - What to do (string)
- `status` - One of: `pending`, `in_progress`, `completed`, `failed`

Optional fields (have defaults):
- `attempts` - Current attempt count (default: 0)
- `max_attempts` - Retry limit (default: 3)
- `result`, `error` - Set by orchestrator

### Known Limitations

This is an educational "mundane" orchestrator - intentionally simple, not bulletproof:

- **Malformed JSON**: Hand-editing `tasks.json` with missing required fields (`id`, `status`, `description`) will cause runtime errors. The orchestrator trusts its input format.
- **Unknown statuses**: Tasks with unexpected status values are counted as "unknown" in stats but may cause the orchestrator to report "ALL COMPLETE" if no valid pending/failed/in_progress tasks exist.

For production use, add input validation or use the MCP server (Tier 3) which enforces the schema.

## Extending

### Custom Task Source

Implement the `TaskSource` interface to connect to different backends:

```python
from orchestrator import TaskSource, Task

class McpTaskSource(TaskSource):
    """Task source using MCP server."""

    def __init__(self, server_url: str):
        self.client = McpClient(server_url)

    def get_next(self) -> Optional[Task]:
        return self.client.call_tool("get_next_task")

    def complete(self, task_id: str, result: str) -> None:
        self.client.call_tool("complete_task", task_id=task_id, result=result)

    # ... implement other methods
```

### Custom Executor

Replace `ClaudeExecutor` with your own implementation:

```python
class CustomExecutor:
    def execute(self, task: Task, context: Optional[str]) -> ExecutionResult:
        # Your execution logic here
        return ExecutionResult(success=True, result="...", confidence=0.9)
```

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Orchestrator                            │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐  │
│  │  TaskSource  │  │   Executor   │  │  CircuitBreaker  │  │
│  │              │  │              │  │                  │  │
│  │  get_next()  │  │  execute()   │  │  is_tripped()   │  │
│  │  complete()  │  │              │  │  record_*()     │  │
│  │  fail()      │  │              │  │                  │  │
│  └──────────────┘  └──────────────┘  └──────────────────┘  │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                    Main Loop                          │   │
│  │                                                       │   │
│  │  while not breaker.is_tripped():                     │   │
│  │      task = source.get_next()                        │   │
│  │      result = executor.execute(task)                 │   │
│  │      if result.confidence >= threshold:              │   │
│  │          source.complete(task.id, result.result)     │   │
│  │      else:                                           │   │
│  │          source.fail(task.id, "low confidence")      │   │
│  │                                                       │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Comparison with Other Tiers

| Tier | What It Is | Task Storage | Execution |
|------|------------|--------------|-----------|
| 0 | Hello World | Text file | Direct Claude |
| 1 | Full Script | JSON file | Tools + Verify |
| 2 | Skill | JSON file | Via Claude Code |
| 3 | MCP Server | JSON (server) | N/A (server only) |
| **4** | **Orchestrator** | **Pluggable** | **Tools + Verify** |

Tier 4 combines the execution logic of Tier 1 with a pluggable task source that could connect to the Tier 3 MCP server.

## Related

- [Tier 0 - Hello World](../tier0-hello-world/)
- [Tier 1 - Ralph Loop](../tier1-ralph-loop/)
- [Tier 3 - MCP Server](../tier3-mcp-server/)
- [Tier 3 - MCP Server TS](../tier3-mcp-server-ts/)

## License

MIT

---

*Part of the [8me](https://github.com/fbratten/8me) autonomous loop toolkit & Adaptivearts.ai™ initiative*
