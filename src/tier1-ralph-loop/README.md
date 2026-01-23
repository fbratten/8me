# Ralph Loop - MVP 1 🔄

> The full autonomous loop with verification, retry logic, and circuit breakers.

## What's Different From Tier 0?

Tier 0 was the "Hello World" - minimal and educational. **Tier 1 adds real functionality**:

| Feature | Tier 0 | Tier 1 |
|---------|--------|--------|
| Task Storage | Plain text | JSON with metadata |
| Claude Integration | Text-only | Tool calling |
| Verification | None | Confidence-based |
| Retry Logic | None | Attempt tracking |
| Safety | MAX_LOOPS only | Full circuit breaker |

## Requirements

- **Python 3.8+**
- **Anthropic API key** (set as `ANTHROPIC_API_KEY` environment variable)

## Quick Start

```bash
# 1. Install dependencies
pip install anthropic

# 2. Set API key
export ANTHROPIC_API_KEY="sk-ant-..."

# 3. Copy example tasks
cp example_tasks.json tasks.json

# 4. Run it!
python ralph_loop.py
```

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        RALPH LOOP MVP 1                         │
│                                                                 │
│  ┌──────────────┐    ┌────────────────┐    ┌─────────────────┐ │
│  │ TaskManager  │───▶│ ClaudeExecutor │───▶│ CircuitBreaker  │ │
│  │  (JSON)      │    │ (Tool Calling) │    │  (Safety)       │ │
│  └──────────────┘    └────────────────┘    └─────────────────┘ │
│         │                    │                     │            │
│         ▼                    ▼                     ▼            │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    ralph_loop.py                          │  │
│  │    while not breaker.tripped():                          │  │
│  │        task = manager.get_next_pending()                 │  │
│  │        outcome = executor.execute(task)                  │  │
│  │        if verify(outcome):                               │  │
│  │            manager.mark_completed(task)                  │  │
│  │        else:                                             │  │
│  │            retry_or_fail(task)                           │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

## Components

### 1. Task Manager (`task_manager.py`)

JSON-based task state management with full CRUD operations.

```python
from task_manager import TaskManager

tm = TaskManager("tasks.json")
task = tm.add_task("Write a haiku about loops")
tm.mark_in_progress(task.id)
tm.mark_completed(task.id, "Code flows like water...")
```

**Task States:**
- `pending` → Ready to execute
- `in_progress` → Currently being worked on
- `completed` → Successfully finished
- `failed` → Gave up after max attempts

### 2. Claude Tools (`claude_tools.py`)

Tool calling integration for structured responses.

```python
from claude_tools import ClaudeTaskExecutor, TaskCompletion

executor = ClaudeTaskExecutor()
outcome = executor.execute_task("Write a haiku")

if isinstance(outcome, TaskCompletion):
    print(f"Result: {outcome.result}")
    print(f"Confidence: {outcome.confidence}")
```

**Tools Claude Can Use:**
- `complete_task` - Report success with confidence
- `fail_task` - Report failure with reason
- `request_clarification` - Ask for more info

### 3. Circuit Breaker (`circuit_breaker.py`)

Safety mechanisms to prevent infinite loops.

```python
from circuit_breaker import CircuitBreaker, CircuitBreakerConfig

config = CircuitBreakerConfig(
    max_iterations=50,      # Hard stop at 50 loops
    max_task_attempts=3,    # Max 3 tries per task
    similarity_threshold=3  # Stop if same error 3x
)
breaker = CircuitBreaker(config)
```

**Trip Conditions:**
- Max iterations reached
- Repeated similar errors
- Identical outputs detected

### 4. Main Loop (`ralph_loop.py`)

The orchestrator that ties it all together.

```python
from ralph_loop import RalphLoop

loop = RalphLoop(
    task_file="tasks.json",
    min_confidence=0.7,  # Retry if confidence < 70%
    verbose=True
)
success = loop.run()
```

## CLI Usage

```bash
# Basic run
python ralph_loop.py

# Custom task file
python ralph_loop.py --tasks my_tasks.json

# Add a task and run
python ralph_loop.py --add "Explain recursion"

# Set confidence threshold
python ralph_loop.py --confidence 0.8

# Set iteration limit
python ralph_loop.py --max-iterations 100

# Quiet mode
python ralph_loop.py --quiet

# Just show stats
python ralph_loop.py --stats-only
```

## Task File Format

```json
{
  "tasks": [
    {
      "id": "1",
      "description": "Write a haiku about loops",
      "status": "pending",
      "attempts": 0,
      "max_attempts": 3,
      "result": null,
      "error": null,
      "created_at": "2026-01-19T00:00:00",
      "completed_at": null
    }
  ],
  "metadata": {
    "created": "2026-01-19T00:00:00",
    "last_updated": "2026-01-19T00:00:00"
  }
}
```

**Required fields per task:** `id`, `description`, `status`

**Optional fields:** `attempts` (default: 0), `max_attempts` (default: 3), `result`, `error`, timestamps

**Note:** The `metadata` section is auto-created if missing. Empty files are also handled gracefully.

## The Verification Loop

```
                    ┌─────────────────┐
                    │  Get Next Task  │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │  Execute Task   │
                    │  (Claude API)   │
                    └────────┬────────┘
                             │
                             ▼
              ┌──────────────┴───────────────┐
              │      Check Outcome Type       │
              └──────────────┬───────────────┘
                             │
         ┌───────────────────┼───────────────────┐
         ▼                   ▼                   ▼
   ┌──────────┐       ┌──────────┐       ┌──────────┐
   │ Complete │       │  Failed  │       │ Clarify  │
   └────┬─────┘       └────┬─────┘       └────┬─────┘
        │                  │                  │
        ▼                  ▼                  ▼
  ┌───────────┐      ┌───────────┐     ┌───────────┐
  │Confidence │      │ Retryable?│     │Mark Failed│
  │  >= 70%?  │      └─────┬─────┘     └───────────┘
  └─────┬─────┘            │
        │            ┌─────┴─────┐
   ┌────┴────┐       ▼           ▼
   ▼         ▼    ┌──────┐  ┌─────────┐
┌──────┐ ┌──────┐ │Retry │  │Permanent│
│ Done │ │Retry │ └──────┘  │ Fail    │
└──────┘ └──────┘           └─────────┘
```

## Key Differences From Tier 0

1. **Tool Calling**: Claude uses structured tools instead of free-form text
2. **Confidence**: Each completion has a confidence score (0.0 - 1.0)
3. **Verification**: Low-confidence results trigger automatic retry
4. **Attempt Tracking**: Tasks remember how many times they've been tried
5. **Circuit Breaker**: Multiple safety conditions prevent runaway loops

## The Philosophy

```
Success = Imperfect AI × Persistent Loop × External Verification
```

Tier 1 adds the verification step that Tier 0 lacked. We don't just trust Claude's output - we check the confidence level and retry if needed.

*For the AI nerds:* This loop-until-done pattern was how things were done before sophisticated orchestration frameworks and multi-agent systems. Sometimes the fundamentals endure because they work.

## Next Steps

Once you understand Tier 1, explore:

| Tier | Name | What It Adds |
|------|------|--------------|
| 2 | `ralph-skill` | Claude Code skill integration |
| 3 | `ralph-mcp-server` | MCP server (Python + TypeScript) |
| 4 | `ralph-orchestrator` | Pluggable orchestrator client |

---

*Part of the [8me](https://github.com/fbratten/8me) autonomous loop toolkit.*

*Part of the [Adaptivearts.ai™](https://adaptivearts.ai) research initiative*
