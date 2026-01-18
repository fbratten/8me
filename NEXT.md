# NEXT.md - 8me

> **[PROJ-AFNPB-GNCIW]** Task tracking for SPINE orchestration

## Current Focus

**Tier 4** - Orchestrator Client (Optional) / **Tier 5** - Documentation

---

## Backlog

### Phase 0 - MVP Starter ("Bare Bones") ✅
- [x] Create minimal self-explanatory script (< 100 lines)
- [x] Add comprehensive comments explaining each step
- [x] Test with simple task (haiku, recursion, fun fact)
- [x] Write beginner-friendly README for this tier

### Tier 1 - Full MVP Script ✅
- [x] Implement proper task file management (tasks.json)
- [x] Add Claude API integration with tool calling
- [x] Implement verification mechanism
- [x] Add circuit breaker logic
- [x] Create example task files

### Tier 2 - Claude Code Skill ✅
- [x] Research skill format and structure
- [x] Create SKILL.md with loop instructions
- [x] Create references/ralph-methodology.md
- [x] Write README with installation instructions

### Tier 3 - MCP Server ✅
- [x] Implement FastMCP server (`mcp-server-ralph-workflow`)
- [x] Define `task://queue` resource
- [x] Define `task://current` resource
- [x] Implement `add_task()` tool
- [x] Implement `complete_task()` tool
- [x] Implement `fail_task()` tool
- [x] Write integration tests

### Tier 4 - Orchestrator Client (Optional)
- [ ] Create async Python orchestrator
- [ ] Implement MCP client connection
- [ ] Build the main loop logic
- [ ] Add iteration limits and circuit breakers

### Tier 5 - Documentation & GitHub Pages
- [ ] Set up GitHub Pages structure
- [ ] Write beginner tutorials
- [ ] Create architecture diagrams
- [ ] Add code walkthrough videos (future)

---

## Completed

### Initialization (2026-01-18)
- [x] Git repository initialized
- [x] Project structure created (SPINE-compatible)
- [x] .mcp.json configured
- [x] Minna Memory configured (.spine/config.json)
- [x] smart-inventory analysis (CLAUDE.md generated)
- [x] SPINE integration added to CLAUDE.md
- [x] NEXT.md task tracking initialized
- [x] Control Tower entry added (PROJ-AFNPB-GNCIW)

---

## Blocked

_Nothing blocked_

---

## Session Notes

### 2026-01-19 - Tier 3 MCP Server Complete
**Agent:** Claude Code (Opus 4.5)

**Actions:**
- Created `src/tier3-mcp-server/` as standalone MCP server package
- Implemented FastMCP server with resources and tools
- Resources: `task://queue`, `task://current`, `task://stats`
- Tools: `add_task`, `start_task`, `complete_task`, `fail_task`, `reset_task`, `get_next_task`, `clear_completed`
- Created pyproject.toml for pip installation
- Unit tests for TaskStore

**SPINE Classification:** Tier 1 (Single-directory, focused deliverable)

**Files Created:**
- `src/tier3-mcp-server/server.py`
- `src/tier3-mcp-server/__init__.py`
- `src/tier3-mcp-server/__main__.py`
- `src/tier3-mcp-server/pyproject.toml`
- `src/tier3-mcp-server/README.md`
- `src/tier3-mcp-server/tests/test_task_store.py`

**Next:** Tier 4 (Orchestrator) or Tier 5 (Documentation)

---

### 2026-01-19 - Tier 2 Skill Complete
**Agent:** Claude Code (Opus 4.5)

**Actions:**
- Created `src/tier2-ralph-skill/` as standalone Claude Code skill
- Implemented SKILL.md with loop methodology instructions
- Created references/ralph-methodology.md background doc
- Sample config and comprehensive README

**SPINE Classification:** Tier 1 (Single-directory, focused deliverable)

**Files Created:**
- `src/tier2-ralph-skill/SKILL.md`
- `src/tier2-ralph-skill/README.md`
- `src/tier2-ralph-skill/sample.ralph-config`
- `src/tier2-ralph-skill/references/ralph-methodology.md`

**Next:** Tier 3 - MCP Server

---

### 2026-01-19 - MVP 1 Complete
**Agent:** Claude Code (Opus 4.5)

**Actions:**
- Created `src/tier1-ralph-loop/` as standalone MVP (separate from Tier 0)
- Implemented `task_manager.py` - JSON-based task state management
- Implemented `claude_tools.py` - Tool calling integration with verification
- Implemented `circuit_breaker.py` - Safety mechanisms (iteration limits, error detection)
- Implemented `ralph_loop.py` - Main orchestrator with CLI
- Created `example_tasks.json` and comprehensive `README.md`
- Set up venv with anthropic via `uv pip`
- Tested successfully: 3 tasks completed at 95% confidence

**SPINE Classification:** Tier 1 (Single-directory, focused deliverable)

**Files Created:**
- `src/tier1-ralph-loop/task_manager.py`
- `src/tier1-ralph-loop/claude_tools.py`
- `src/tier1-ralph-loop/circuit_breaker.py`
- `src/tier1-ralph-loop/ralph_loop.py`
- `src/tier1-ralph-loop/__init__.py`
- `src/tier1-ralph-loop/README.md`
- `src/tier1-ralph-loop/example_tasks.json`
- `src/tier1-ralph-loop/requirements.txt`

**Next:** Phase 2 - MCP Server

---

### 2026-01-18 - MVP 0 Complete
**Agent:** Claude Code (Opus 4.5)

**Actions:**
- Created `src/tier0-hello-world/ralph_hello_world.py` (~90 lines)
- Heavily commented for educational clarity
- Created sample `tasks.txt` with demo tasks
- Wrote comprehensive README.md
- Tested successfully: 3 tasks completed in one run

**SPINE Classification:** Tier 1 (Single-directory, focused deliverable)

**Files Created:**
- `src/tier0-hello-world/ralph_hello_world.py`
- `src/tier0-hello-world/tasks.txt`
- `src/tier0-hello-world/README.md`

**Next:** Phase 1 - Full MVP with verification and retry logic

---

### 2026-01-18 - Project Initialization
**Agent:** Claude Code (Opus 4.5)

**Actions:**
- Initialized git (main branch, fbratten)
- Created SPINE-compatible project structure
- Processed KB materials (Ralph Wiggum methodology)
- Ran smart-inventory analysis
- Added SPINE tiered protocol to CLAUDE.md
- Created ai-memory structure with project context

**SPINE Classification:** Tier 2 (Multi-file project initialization)

**SPINE Usage:**
- MCP servers used:
  - smart-inventory: CLAUDE.md generation
  - minna-memory: Configuration prepared

**Next:** ~~Create bare-bones MVP script (Priority 0)~~ ✅

---

## Key Reminders

1. **Never delete files** - Move to `archived/YYYY-MM-DD/` instead
2. **Classify every task** by SPINE tier before starting
3. **Document SPINE usage** for Tier 2/3 tasks
4. **Update NEXT.md** after each work session
5. **Don't re-run smart-inventory analyze** - it overwrites CLAUDE.md!
6. **Use Minna Memory** for ADRs, error resolutions, and patterns
