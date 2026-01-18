# 8me - Autonomous Loop Toolkit

> **[PROJ-AFNPB-GNCIW]** Multi-tiered "Ralph Wiggum" autonomous loop solution with MCP integration

## Overview

8me provides tools for implementing autonomous software engineering through persistent, recursive execution loops. Based on the "Ralph Wiggum" methodology (popularized by Geoffrey Huntley), it embraces iterative success over one-shot perfection.

*For the AI nerds:* This simple loop-until-done pattern was the common approach before sophisticated gating mechanisms, multi-agent orchestration frameworks, and the explosion of agentic tooling. Sometimes the old ways persist because they work.

## Core Concept

```
┌──────────────────────────────────────────────────────────────┐
│                     The Ralph Loop                            │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│    ┌─────────┐      ┌─────────┐      ┌─────────┐            │
│    │  READ   │─────▶│ EXECUTE │─────▶│ VERIFY  │            │
│    │  Task   │      │  Task   │      │ Success │            │
│    └─────────┘      └─────────┘      └────┬────┘            │
│         ▲                                  │                 │
│         │                    ┌─────────────┴─────────────┐  │
│         │                    │                           │  │
│         │              FAIL ▼                     PASS ▼ │  │
│         │           ┌─────────┐                ┌─────────┐  │
│         └───────────│  RETRY  │                │  DONE   │  │
│                     └─────────┘                └─────────┘  │
│                                                               │
└──────────────────────────────────────────────────────────────┘

Success = Imperfect AI × Persistent Loop × External Verification
```

## Deliverables

Each tier is a **standalone product** that works independently:

| Tier | Component | Status | Description |
|------|-----------|--------|-------------|
| 0 | `ralph-hello-world` | ✅ Complete | Single-file educational demo (~90 lines) |
| 1 | `ralph-loop-script` | ✅ Complete | Full Python CLI with verification & retry |
| 2 | `ralph-skill` | ✅ Complete | Claude Code skill integration |
| 3 | `ralph-mcp-server` | ✅ Complete | MCP Server with typed tools |

## Quick Start

### Tier 0 - Hello World (Simplest)
```bash
cd src/tier0-hello-world
pip install anthropic
export ANTHROPIC_API_KEY="sk-ant-..."
python ralph_hello_world.py
```

### Tier 1 - Full Loop (Production-ready)
```bash
cd src/tier1-ralph-loop
source ../../.venv/bin/activate
python ralph_loop.py --add "Write a haiku about loops"
python ralph_loop.py
```

### Tier 2 - Claude Code Skill
```bash
# Copy to Claude Code skills directory
cp -r src/tier2-ralph-skill ~/.claude/skills/ralph-loop

# Then in Claude Code:
/ralph add Write unit tests for auth module
/ralph
```

## Project Structure

```
8me/
├── src/
│   ├── tier0-hello-world/     # ✅ Simplest loop (~90 lines)
│   │   ├── ralph_hello_world.py
│   │   ├── tasks.txt
│   │   └── README.md
│   ├── tier1-ralph-loop/      # ✅ Full loop with verification
│   │   ├── ralph_loop.py
│   │   ├── task_manager.py
│   │   ├── claude_tools.py
│   │   ├── circuit_breaker.py
│   │   └── README.md
│   ├── tier2-ralph-skill/     # ✅ Claude Code skill
│   │   ├── SKILL.md
│   │   ├── references/
│   │   └── README.md
│   └── tier3-mcp-server/      # ✅ MCP Server
│       ├── server.py
│       ├── pyproject.toml
│       ├── tests/
│       └── README.md
├── ai-memory/                  # AI context persistence
├── KB/                         # Knowledge base
├── CLAUDE.md                   # SPINE integration
└── NEXT.md                     # Task tracking
```

## Documentation

- Each tier has its own README with full documentation
- See [ai-memory/shared/](./ai-memory/shared/) for project context
- Showcase coming soon at [8me-showcase](https://github.com/fbratten/8me-showcase)

## References

- [Ralph Wiggum Methodology](./KB/references/) - Background docs
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [FastMCP](https://gofastmcp.com/)

## License

MIT License - See LICENSE file for details.

---

*Built with SPINE orchestration framework*
