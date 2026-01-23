# Ralph Hello World 🔄

> The simplest possible autonomous AI loop. Under 100 lines. Crystal clear.

## What Is This?

This is the **"Hello World"** of autonomous AI loops. It demonstrates the core concept that powers tools like Claude Code's "Ralph Wiggum" mode:

```
┌─────────────────────────────────────────────────────────────┐
│                     THE RALPH LOOP                          │
│                                                             │
│    ┌──────────┐     ┌──────────┐     ┌──────────┐          │
│    │   READ   │────▶│  EXECUTE │────▶│   MARK   │          │
│    │   task   │     │   task   │     │   DONE   │          │
│    └──────────┘     └──────────┘     └────┬─────┘          │
│         ▲                                  │                │
│         │              ┌───────────────────┘                │
│         │              │                                    │
│         └──────────────┘                                    │
│              LOOP UNTIL ALL DONE                            │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

## Why "Ralph Wiggum"?

Named after the Simpsons character known for oblivious but relentless persistence. The methodology was popularized by Geoffrey Huntley for autonomous AI coding workflows. The philosophy:

> **Don't aim for perfection on the first shot. Loop persistently until the job is done.**

AI models are stochastic—they might not nail it the first time. Instead of fighting this, embrace it: **iterate, verify, repeat**.

*For the AI nerds:* This simple loop-until-done pattern was the common approach before all the bells and whistles—before sophisticated gating mechanisms, multi-agent orchestration frameworks, and the explosion of agentic tooling we see today. Sometimes the old ways persist because they work.

## Requirements

- **Python 3.8+**
- **Anthropic API key**

## Quick Start

```bash
# 1. Install the only dependency
pip install anthropic

# 2. Set your API key
export ANTHROPIC_API_KEY="sk-ant-..."

# 3. Run it!
python ralph_hello_world.py
```

## How It Works

### The Task File (`tasks.txt`)

```
# Comments start with #
# Completed tasks start with [DONE]

Write a haiku about programming
[DONE] Explain recursion
Give me a fun fact about 42
```

### The Loop (simplified)

```python
while True:
    task = find_next_incomplete_task()
    if task is None:
        break  # All done!

    response = ask_claude(task)
    print(response)
    mark_task_done(task)
```

That's it. Read → Execute → Mark Done → Repeat.

## The Code Explained

| Function | What It Does |
|----------|--------------|
| `read_tasks()` | Loads `tasks.txt` into memory |
| `find_next_task()` | Finds first line not marked `[DONE]` |
| `ask_claude()` | Sends task to Claude, gets response |
| `mark_task_done()` | Prepends `[DONE]` and saves file |
| `main()` | The loop that ties it all together |

## What's NOT Here (Intentionally)

This is a teaching tool. For simplicity, we skip:

- ❌ Error retry logic
- ❌ Verification that Claude actually completed the task
- ❌ MCP integration
- ❌ Parallel execution
- ❌ Persistent state beyond the file

These are covered in higher tiers (MVP 1-3).

## Next Steps

Once you understand this, explore:

| Tier | Name | What It Adds |
|------|------|--------------|
| 1 | `ralph-loop-script` | Task verification, retry logic, JSON state |
| 2 | `ralph-skill` | Claude Code skill integration |
| 3 | `ralph-mcp-server` | MCP server (Python + TypeScript) |
| 4 | `ralph-orchestrator` | Pluggable orchestrator client |

## The Core Insight

The power isn't in the AI being perfect—it's in the **loop being relentless**.

```
Success = Imperfect AI × Persistent Loop × External Verification
```

---

*Part of the [8me](https://github.com/fbratten/8me) autonomous loop toolkit.*

*Part of the [Adaptivearts.ai™](https://adaptivearts.ai) research initiative*
