# Project Context - 8me

> **[PROJ-AFNPB-GNCIW] 8me @ D:\temp\myprojects\8me-mcp**

## Overview

8me is a multi-leveled solution implementing the "Ralph Wiggum" autonomous recursive loop methodology with MCP (Model Context Protocol) server integration.

## What This Project Is About

The project creates tools that enable autonomous software engineering through persistent, recursive execution loops. Named after the Ralph Wiggum methodology (popularized by Geoffrey Huntley), it embraces the stochastic nature of LLMs by using "dumber, more persistent loops" that achieve success through iteration rather than perfection.

## Core Concept

Instead of striving for perfect "zero-shot" code generation, the system:
1. **Reads** the current task state from external storage
2. **Executes** the task using an LLM
3. **Verifies** success via programmatic checks
4. **Loops** if verification fails, with fresh context

This "Stateful World, Stateless Agent" pattern externalizes state to the filesystem, making progress persistent even when the agent is reset.

## Deliverables

1. **Python Script** - Standalone implementation of the autonomous loop
2. **Anthropic Skill** - Packaged skill for Claude Code integration
3. **MCP Server** - Modular server implementing the workflow protocol
4. **GitHub Pages Documentation** - Educational, pedagogical content for AI newcomers

## Target Audience

- AI enthusiasts learning about agentic workflows
- Developers wanting to implement autonomous coding assistants
- Teams seeking reproducible, portable AI tooling

## Key Technologies

- **Python** - Primary language
- **FastMCP** - MCP server implementation
- **Anthropic SDK** - Claude API integration
- **MCP Protocol** - Universal tool interface

## Repository Architecture

| Repository | Location | Purpose |
|------------|----------|---------|
| **8me** (private) | `D:\temp\myprojects\8me-mcp` | Main development, all MVPs |
| **8me-showcase** (public) | `D:\temp\myprojects\8me-mcp-showcase` | Educational demos, labs, GitHub Pages |

- GitHub (private): https://github.com/fbratten/8me
- GitHub (public): https://github.com/fbratten/8me-showcase

## Showcase Strategy

Each MVP is designed as a **standalone product** that visitors can download and use independently:

| MVP | Product Name | Description |
|-----|--------------|-------------|
| Tier 0 | `ralph-hello-world` | Single-file, ultra-clear "Hello World" |
| Tier 1 | `ralph-loop-script` | Full Python script with task management |
| Tier 2 | `ralph-skill` | Anthropic Skill for Claude Code |
| Tier 3 | `ralph-mcp-server` | Full MCP server implementation |

The showcase repository hosts:
- Interactive demos and labs
- Beginner-friendly tutorials
- GitHub Pages educational site
- Links to download standalone MVP products

**Showcase Procedures Reference:**
- `D:\temp\myprojects\showcasing-projects` - Showcase patterns and templates
- `D:\temp\myprojects\pipeline-build-for-publishing` - Publishing automation
