# Tier 3.5 - Orchestration Concepts

> Conceptual documentation and pseudo-code for AI agent orchestration patterns

## Overview

This tier bridges the gap between the MCP Server (Tier 3) and the educational showcase (Tier 5). It provides conceptual understanding of different orchestration approaches, from simple loops to sophisticated multi-agent systems.

**Type:** Conceptual / Educational Documentation
**Location:** Lives in 8me-showcase with links back to 8me code examples

## Table of Contents

1. [Orchestration Fundamentals](./01-fundamentals.md)
2. [Pattern Library](./02-patterns.md)
3. [Provider Comparison](./03-providers.md)
4. [SPINE Integration](./04-spine-integration.md)
5. [Minna Memory Showcase](./05-minna-memory.md)

## Quick Reference

### The Evolution

```
Simple Loop → Verification Loop → Gated Execution → Multi-Agent → Self-Play
     ↑              ↑                  ↑               ↑           ↑
   Tier 0        Tier 1           Tier 3.5        Advanced    SPINE
```

### Key Concepts Covered

| Concept | What It Solves |
|---------|----------------|
| **Oscillation** | Refining outputs through perspective switching |
| **Gating** | Pre/post-condition enforcement |
| **Drift Prevention** | Keeping agents aligned with intent |
| **Self-Play** | Internal debate for quality assurance |
| **Circuit Breaking** | Safety limits and failure detection |

## Why This Tier Exists

Before sophisticated orchestration frameworks like LangChain, CrewAI, or AutoGen, developers built simple loops. The "Ralph Wiggum" approach (loop until done) is the foundation that these frameworks build upon.

Understanding these fundamentals helps you:
1. Choose the right level of complexity for your use case
2. Debug when frameworks fail
3. Build custom solutions when needed
4. Appreciate why certain patterns exist

---

*This tier is documentation-only. For working code, see Tiers 0-3.*
