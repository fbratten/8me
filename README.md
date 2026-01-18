# 8me - Autonomous Loop Toolkit

> **[PROJ-AFNPB-GNCIW]** Multi-leveled "Ralph Wiggum" autonomous loop solution with MCP integration

## Overview

8me provides tools for implementing autonomous software engineering through persistent, recursive execution loops. Based on the "Ralph Wiggum" methodology, it embraces iterative success over one-shot perfection.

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
```

## Deliverables

| Tier | Component | Description |
|------|-----------|-------------|
| 1 | Python Script | Standalone autonomous loop implementation |
| 2 | Anthropic Skill | Integrated Claude Code skill |
| 3 | MCP Server | Modular `mcp-server-ralph-workflow` |
| 4 | Documentation | Educational GitHub Pages for AI newcomers |

## Quick Start

```bash
# Clone the repository
git clone https://github.com/fbratten/8me.git
cd 8me

# Set up Python environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Project Structure

```
8me/
├── src/                    # Source code
│   ├── script/            # Tier 1: Simple script
│   ├── skill/             # Tier 2: Anthropic Skill
│   └── mcp_server/        # Tier 3: MCP Server
├── docs/                   # Documentation
├── tests/                  # Test suite
├── KB/                     # Knowledge base
└── ai-memory/             # AI context persistence
```

## Documentation

See the [docs](./docs/) folder or visit our [GitHub Pages](https://fbratten.github.io/8me-showcase) (coming soon).

## References

- [Ralph Wiggum Methodology](https://github.com/anthropics/claude-code/blob/main/plugins/ralph-wiggum/README.md)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [FastMCP](https://gofastmcp.com/)

## License

MIT License - See LICENSE file for details.

---

*Built with SPINE orchestration framework*
