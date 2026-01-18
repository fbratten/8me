# NEXT.md - 8me

> **[PROJ-AFNPB-GNCIW]** Task tracking for SPINE orchestration

## Current Focus

**Phase 1** - MVP Starter (Bare Bones Script)

---

## Backlog

### Phase 0 - MVP Starter ("Bare Bones")
- [ ] Create minimal self-explanatory script (< 100 lines)
- [ ] Add comprehensive comments explaining each step
- [ ] Test with simple task (e.g., "fix typo" scenario)
- [ ] Write beginner-friendly README for this tier

### Phase 1 - Full MVP Script
- [ ] Implement proper task file management (tasks.json)
- [ ] Add Claude API integration with tool calling
- [ ] Implement verification mechanism
- [ ] Add circuit breaker logic
- [ ] Create example task files

### Phase 2 - MCP Server
- [ ] Implement FastMCP server (`mcp-server-ralph-workflow`)
- [ ] Define `task://queue` resource
- [ ] Define `task://current` resource
- [ ] Implement `add_task()` tool
- [ ] Implement `complete_task()` tool
- [ ] Implement `fail_task()` tool
- [ ] Write integration tests

### Phase 3 - Orchestrator Client
- [ ] Create async Python orchestrator
- [ ] Implement MCP client connection
- [ ] Build the main loop logic
- [ ] Add iteration limits and circuit breakers

### Phase 4 - Anthropic Skill
- [ ] Package as Claude Code skill
- [ ] Test integration with Claude Code
- [ ] Document skill installation

### Phase 5 - Documentation & GitHub Pages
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

**Next:** Create bare-bones MVP script (Priority 0)

---

## Key Reminders

1. **Never delete files** - Move to `archived/YYYY-MM-DD/` instead
2. **Classify every task** by SPINE tier before starting
3. **Document SPINE usage** for Tier 2/3 tasks
4. **Update NEXT.md** after each work session
5. **Don't re-run smart-inventory analyze** - it overwrites CLAUDE.md!
6. **Use Minna Memory** for ADRs, error resolutions, and patterns
