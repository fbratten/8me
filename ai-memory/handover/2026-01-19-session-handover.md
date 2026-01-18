# Session Handover - 8me

> **Date:** 2026-01-19
> **Project:** [PROJ-AFNPB-GNCIW] 8me @ D:\temp\myprojects\8me-mcp
> **Agent:** Claude Code (Opus 4.5)

---

## Quick Context

8me is a **multi-tiered "Ralph Wiggum" autonomous loop toolkit** with MCP integration. It teaches the core concept: *loop persistently until the job is done*.

*For the AI nerds:* This simple loop-until-done pattern was the common approach before sophisticated gating mechanisms, multi-agent orchestration frameworks, and the explosion of agentic tooling. Sometimes the old ways persist because they work.

**Repositories:**
- Private (dev): https://github.com/fbratten/8me
- Public (showcase): https://github.com/fbratten/8me-showcase (not yet populated)

---

## Completed Tiers

### Tier 0 - Ralph Hello World ✅
**Location:** `src/tier0-hello-world/`

| File | Purpose |
|------|---------|
| `ralph_hello_world.py` | ~90 lines, the simplest loop |
| `tasks.txt` | Sample tasks for demo |
| `README.md` | Educational documentation |

### Tier 1 - Ralph Loop Script ✅
**Location:** `src/tier1-ralph-loop/`

| File | Purpose |
|------|---------|
| `task_manager.py` | JSON-based task state management |
| `claude_tools.py` | Tool calling with confidence verification |
| `circuit_breaker.py` | Safety mechanisms |
| `ralph_loop.py` | Main orchestrator with CLI |

**Features:** JSON tasks, tool calling, confidence verification, circuit breaker, CLI

### Tier 2 - Ralph Skill ✅
**Location:** `src/tier2-ralph-skill/`

| File | Purpose |
|------|---------|
| `SKILL.md` | Main skill instructions |
| `references/ralph-methodology.md` | Background on approach |
| `sample.ralph-config` | Example configuration |

**Commands:** `/ralph`, `/ralph add`, `/ralph status`, `/ralph list`, `/ralph reset`

### Tier 3 - MCP Server ✅
**Location:** `src/tier3-mcp-server/`

| File | Purpose |
|------|---------|
| `server.py` | FastMCP server implementation |
| `pyproject.toml` | Package configuration |
| `tests/test_task_store.py` | Unit tests |

**Resources:**
- `task://queue` - All tasks with status
- `task://current` - Currently executing task
- `task://stats` - Task statistics

**Tools:**
- `add_task()` - Add new task
- `start_task()` - Begin working on task
- `complete_task()` - Mark task completed
- `fail_task()` - Mark task failed
- `reset_task()` - Reset failed task
- `get_next_task()` - Get next pending
- `clear_completed()` - Remove completed tasks

---

## Current State

```
8me-mcp/
├── src/
│   ├── tier0-hello-world/     ← ✅ COMPLETE
│   ├── tier1-ralph-loop/      ← ✅ COMPLETE
│   ├── tier2-ralph-skill/     ← ✅ COMPLETE
│   └── tier3-mcp-server/      ← ✅ COMPLETE
├── .venv/                      ← Virtual environment
├── ai-memory/                  ← Context files
├── KB/references/              ← Methodology docs
├── CLAUDE.md                   ← SPINE integration
├── README.md                   ← Updated
├── NEXT.md                     ← Task tracking
└── .spine/minna.db             ← Minna Memory
```

---

## What's Next

### Tier 4 - Orchestrator Client (Optional)
- Async Python client that connects to MCP server
- Implements the main loop logic client-side

### Tier 5 - Documentation & GitHub Pages
- Set up 8me-showcase repository
- GitHub Pages educational site
- Beginner tutorials

---

## Key Files to Read on Resume

| Priority | File | Why |
|----------|------|-----|
| 1 | `CLAUDE.md` | SPINE protocol, capabilities |
| 2 | `NEXT.md` | Current tasks, backlog |
| 3 | `README.md` | Project overview with tier status |
| 4 | `ai-memory/shared/showcase-strategy.md` | Dual-repo architecture |

---

## Important Context

### All Core Tiers Complete
- Tier 0: `ralph-hello-world` ✅
- Tier 1: `ralph-loop-script` ✅
- Tier 2: `ralph-skill` ✅
- Tier 3: `ralph-mcp-server` ✅

### Minna Memory
Project context stored - use `memory_recall` with entity "8me":
- purpose, tier0_status, tier1_status, tier2_status, tier3_status, architecture

---

## Commands Reference

```bash
# Run Tier 0
cd src/tier0-hello-world && python3 ralph_hello_world.py

# Run Tier 1
cd src/tier1-ralph-loop && source ../../.venv/bin/activate && python3 ralph_loop.py

# Run Tier 3 MCP Server
cd src/tier3-mcp-server && pip install -e . && ralph-mcp
```

---

## Session Stats

- **Tier 0:** ✅ Complete
- **Tier 1:** ✅ Complete
- **Tier 2:** ✅ Complete
- **Tier 3:** ✅ Complete
- **Minna Memory:** 6 memories stored
- **Core deliverables:** DONE

---

*"All four tiers complete. The loop persists."*
