# Showcase Strategy - 8me

> How 8me deliverables become publicly accessible educational resources

## Repository Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           8me Repository Ecosystem                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│   PRIVATE (Development)              PUBLIC (Showcase)                       │
│   ─────────────────────              ──────────────────                      │
│                                                                              │
│   ┌─────────────────────┐            ┌─────────────────────┐                │
│   │ 8me                 │            │ 8me-showcase        │                │
│   │ (fbratten/8me)      │───────────▶│ (fbratten/          │                │
│   │                     │  publish   │  8me-showcase)      │                │
│   │ D:\temp\myprojects\ │            │                     │                │
│   │ 8me-mcp             │            │ D:\temp\myprojects\ │                │
│   │                     │            │ 8me-mcp-showcase    │                │
│   │ Contains:           │            │                     │                │
│   │ - All MVP source    │            │ Contains:           │                │
│   │ - Development docs  │            │ - Demos & Labs      │                │
│   │ - Tests             │            │ - Examples          │                │
│   │ - SPINE integration │            │ - Tutorials         │                │
│   └─────────────────────┘            │ - Download links    │                │
│                                      │ - GitHub Pages      │                │
│                                      └─────────────────────┘                │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

## MVP as Standalone Products

Each MVP tier is designed to be a **standalone, downloadable product** that visitors can use independently:

| MVP Tier | Product Name | Target Audience | Standalone? |
|----------|--------------|-----------------|-------------|
| Tier 0 | `ralph-hello-world` | Complete beginners | Yes - single file |
| Tier 1 | `ralph-loop-script` | Developers learning loops | Yes - pip installable |
| Tier 2 | `ralph-skill` | Claude Code users | Yes - skill package |
| Tier 3 | `ralph-mcp-server` | MCP ecosystem users | Yes - MCP server |

### Product Packaging Requirements

Each MVP product MUST include:
- [ ] Self-contained code (no external 8me dependencies)
- [ ] Its own README with quick start
- [ ] Requirements/dependencies clearly listed
- [ ] Example usage / demo script
- [ ] License file

## Showcase Repository Purpose

**Location:** `D:\temp\myprojects\8me-mcp-showcase`
**Online:** https://github.com/fbratten/8me-showcase

The showcase repository is the **public-facing educational hub**:

### Content Types

1. **Demos** - Interactive examples visitors can run immediately
2. **Labs** - Step-by-step guided exercises
3. **Examples** - Code snippets and use cases
4. **Tutorials** - Written guides with explanations
5. **Downloads** - Links to standalone MVP products

### GitHub Pages

The showcase will be hosted on GitHub Pages with:
- Landing page explaining the Ralph Wiggum methodology
- Interactive demo (if feasible)
- Links to download each MVP tier
- Documentation and tutorials
- Eventually: video walkthroughs

## Publishing Workflow

```
8me (private)                    8me-showcase (public)
     │                                  │
     │  1. Complete MVP                 │
     │  2. Package as standalone        │
     │  3. Create demo materials        │
     ├─────────────────────────────────▶│
     │  4. Copy/publish to showcase     │
     │                                  │
     │  5. Update showcase README       │
     │  6. Update GitHub Pages          │
     │                                  ▼
     │                           Visitors can:
     │                           - Browse demos
     │                           - Download products
     │                           - Clone for learning
```

## Reference Projects for Showcase Management

The procedures for managing showcase projects are documented in:

| Project | Location | Purpose |
|---------|----------|---------|
| **showcasing-projects** | `D:\temp\myprojects\showcasing-projects` | Templates and patterns for creating showcase repos |
| **pipeline-build-for-publishing** | `D:\temp\myprojects\pipeline-build-for-publishing` | Automation for building and publishing showcases |

### Future: Automated Pipeline

When the pipeline is ready:
1. Tag a release in 8me
2. Pipeline extracts and packages MVPs
3. Generates showcase content
4. Publishes to 8me-showcase
5. Updates GitHub Pages

## Key Principles

1. **Separation of Concerns** - Development stays private, education goes public
2. **Standalone Products** - Each MVP works without the main repo
3. **Educational Focus** - Showcase is for learning, not full implementation
4. **Progressive Disclosure** - Tier 0 → Tier 3 learning path
5. **Continuous Sync** - Shuffle content to showcase as MVPs complete

## File Locations Summary

| Path | Type | Description |
|------|------|-------------|
| `D:\temp\myprojects\8me-mcp` | Private | Main development repo |
| `D:\temp\myprojects\8me-mcp-showcase` | Public | Educational showcase |
| `D:\temp\myprojects\showcasing-projects` | Reference | Showcase patterns |
| `D:\temp\myprojects\pipeline-build-for-publishing` | Reference | Publishing automation |
