# NEXT.md - 8me

> **[PROJ-AFNPB-GNCIW]** Task tracking for SPINE orchestration

## Current Focus

**All Tiers Complete** / **Backlog** - Claude Desktop testing, SPINE Song, Public Release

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

### Tier 3.5 - Orchestration (Conceptual) ✅
- [x] Document different orchestration approaches
- [x] List major providers (LangChain, CrewAI, AutoGen, etc.)
- [x] Create pseudo-code for orchestration patterns:
  - [x] Self-play orchestration
  - [x] Oscillation patterns
  - [x] Gating mechanisms
  - [x] Drift prevention
- [x] SPINE promotion section (atomic, DIALECTIC, Adaptive MCP)
- [x] Minna Memory showcase (portability, edge cases)

### Tier 3 - MCP Server (TypeScript Variant) ✅
- [x] Create TypeScript version of ralph-mcp-server
- [x] Match Python variant functionality (resources + tools)
- [x] Add to package.json for npm installation
- [ ] Test with Claude Desktop

### Tier 4 - Orchestrator Client ✅
- [x] Create simplified "mundane" orchestrator (basic loop client)
- [x] Pluggable TaskSource interface (JSON file, extensible to MCP)
- [x] Build the main loop logic
- [x] Add iteration limits and circuit breakers

### Tier 5 - Documentation & GitHub Pages (In Progress)
- [x] Set up GitHub Pages structure (8me-showcase)
- [x] Bidirectional linking (showcase ↔ dev repo)
- [x] Write beginner tutorials (Lab 01 sample)
- [x] Create architecture diagrams (docs/architecture-diagrams.md)
- [ ] Add code walkthrough videos (future)

### Tier 5.5 - Exhaustive Labs Curriculum ✅
- [x] Labs curriculum structure defined (15 labs)
- [x] Lab 01 sample created
- [x] Beginner Labs (01-03): First loop, external state, verification
- [x] Intermediate Labs (04-07): JSON tasks, tool calling, circuit breakers
- [x] Advanced Labs (08-12): Orchestration, multi-agent, gating, memory
- [x] Integration Labs (13-15): MCP deployment, skill dev, E2E workflow

### Backlog - SPINE Song Showcase
- [ ] Create clickable GIF preview (~9 sec) for "Coding Flow State - SPINE"
- [ ] Upload full song to YouTube (unlisted)
- [ ] Add to 8me-showcase GitHub Pages with YouTube link
- [ ] Song genre: jazz, r&b, drops, dubstep ("coding flow" theme)
- [ ] Lyrics reference: TraceScope, Context Stack, RootId, SpanId, ParentId, SPINE reactor
- [ ] Use Music-Video-Creator project for reactive visuals
  - Location: D:\temp\myprojects\Music-Video-Creator
  - Tech: Python, STFT audio analysis, beat detection, 13 visual styles
  - Recommended: `reactive_disk_gpu` or `beat_pulse` style
  - Output: MP4 → extract GIF for preview, full video to YouTube
  - CLI: `python main.py input.wav --style reactive_disk_gpu --youtube`

### Backlog - Hosting Strategy
- [ ] Evaluate hosting MCP Server (Tier 3) publicly
- [ ] Interactive demo playground options
- [ ] Cloud deployment patterns (fly.io, Railway, etc.)
- [ ] Hosted skill installation experience

### Backlog - GitHub Public Release
- [x] Create CONTRIBUTING.md (state "not accepting contributions")
- [x] Create release checklist (docs/github-public-release-checklist.md)
- [ ] Disable Issues, Projects, Wiki in repo settings (manual in GitHub UI)
- [ ] Set up branch protection (require CODEOWNER approval)
- [ ] Coordinate public release: 8me + 8me-showcase together
- [ ] Verify all cross-repo links work after public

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

### 2026-01-19 - Tier 3.5 & 5 Documentation Complete
**Agent:** Claude Code (Opus 4.5)

**Actions:**
- Created `src/tier3.5-orchestration-concepts/` with 5 conceptual documents
  - `01-fundamentals.md` - Core loop patterns with pseudo-code
  - `02-patterns.md` - Advanced patterns (self-play, oscillation, gating, drift)
  - `03-providers.md` - Provider comparison (LangChain, CrewAI, AutoGen, etc.)
  - `04-spine-integration.md` - SPINE concepts (context stacks, DIALECTIC, multi-provider)
  - `05-minna-memory.md` - Cross-session persistence showcase
- Created `src/tier5.5-labs-curriculum/README.md` - 15-lab curriculum outline
- Created `8me-mcp-showcase/` local structure (separate repo at /mnt/d/temp/myprojects/8me-mcp-showcase/)
  - Jekyll config, index, README
  - Labs index and Lab 01 sample
  - Tutorials and concepts index pages
- Enhanced SPINE coverage with multi-provider routing, conflict resolution, atomic instrumentation

**SPINE Classification:** Tier 1 (Documentation creation)

**Files Created:**
- `src/tier3.5-orchestration-concepts/` (6 files)
- `src/tier5.5-labs-curriculum/README.md`
- `/mnt/d/temp/myprojects/8me-showcase/` (8 files)
- Updated `ai-memory/shared/showcase-requirements.md`

**Next:** Tier 4 (Orchestrator Client) or hosting strategy backlog

---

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
