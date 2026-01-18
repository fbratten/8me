# Decisions Log - 8me

> Key architectural and design decisions

## ADR-001: Use MCP for Task State Management

**Date**: 2026-01-18
**Status**: Accepted

**Context**: The Ralph Wiggum methodology traditionally uses text files (PROMPT.md, @fix_plan.md) for task state. We need a more robust, type-safe approach.

**Decision**: Implement a dedicated MCP Server (`mcp-server-ralph-workflow`) for task state management.

**Rationale**:
- Type-safe API eliminates parsing errors
- Observable and auditable operations
- Supports both local (stdio) and remote (HTTP) deployment
- Aligns with modern MCP ecosystem

**Consequences**:
- Adds complexity vs. simple file approach
- Requires MCP runtime in deployment environment
- Provides better reliability and debugging

---

## ADR-002: Python as Primary Language

**Date**: 2026-01-18
**Status**: Accepted

**Context**: Need to choose implementation language for all deliverables.

**Decision**: Use Python for all components.

**Rationale**:
- FastMCP provides excellent MCP server support
- Anthropic SDK is Python-first
- Educational audience likely familiar with Python
- Rich ecosystem for async operations

**Consequences**:
- All team members need Python competency
- Deployment requires Python runtime
- Enables rapid prototyping

---

## ADR-003: Multi-Tier Deliverable Strategy

**Date**: 2026-01-18
**Status**: Accepted

**Context**: Users have different skill levels and deployment needs.

**Decision**: Provide three levels of the solution:
1. Simple Python script (beginner-friendly)
2. Anthropic Skill (integrated into Claude Code)
3. Full MCP Server (advanced, portable)

**Rationale**:
- Meets users where they are
- Educational progression from simple to complex
- Each tier builds on the previous

**Consequences**:
- More code to maintain
- Documentation must cover all levels
- Testing across all tiers

---

## ADR-004: Dual-Repository Showcase Architecture

**Date**: 2026-01-18
**Status**: Accepted

**Context**: Need to balance private development with public educational content for newcomers.

**Decision**: Use a dual-repository architecture:
- `8me` (private) - Main development, all MVPs, SPINE integration
- `8me-showcase` (public) - Educational demos, labs, GitHub Pages

**Rationale**:
- Keeps development private while providing public learning resources
- Each MVP becomes a standalone downloadable product
- Showcase can evolve independently (more beginner-friendly)
- GitHub Pages provides accessible educational platform

**Consequences**:
- Requires maintaining two repositories
- Need publishing workflow to sync content
- Each MVP must be packaged as standalone product

**Reference Projects**:
- `D:\temp\myprojects\showcasing-projects` - Showcase patterns
- `D:\temp\myprojects\pipeline-build-for-publishing` - Publishing automation
