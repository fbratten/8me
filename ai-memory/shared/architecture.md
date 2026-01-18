# Architecture - 8me

> System design decisions for the Ralph-MCP hybrid architecture

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    8me Architecture                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   ┌─────────────────┐     ┌─────────────────────────────────┐  │
│   │  Orchestrator   │────▶│     MCP Workflow Server         │  │
│   │   (Client)      │     │   (mcp-server-ralph-workflow)   │  │
│   │                 │     │                                  │  │
│   │  - Run loop     │     │  Resources:                      │  │
│   │  - Call Claude  │     │    - task://queue                │  │
│   │  - Execute tools│     │    - task://current              │  │
│   │                 │     │                                  │  │
│   └────────┬────────┘     │  Tools:                          │  │
│            │              │    - add_task()                  │  │
│            │              │    - complete_task()             │  │
│            ▼              │    - fail_task()                 │  │
│   ┌─────────────────┐     └─────────────────────────────────┘  │
│   │  Claude API     │                                          │
│   │  (LLM Engine)   │                                          │
│   └─────────────────┘                                          │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

## Core Components

### 1. Workflow MCP Server
- **Purpose**: Manages task state in a type-safe, structured way
- **Resources**: Exposes task queue and current task as readable resources
- **Tools**: Provides add/complete/fail operations for task management
- **Transport**: Stdio for local, SSE/HTTP for remote

### 2. Orchestrator Client
- **Purpose**: Implements the recursive "while true" loop
- **Flow**: Read → Execute → Verify → Update → Repeat
- **Integration**: Connects to Claude API and MCP servers

### 3. Stop Hook / Circuit Breaker
- **Purpose**: Prevents infinite loops and premature exits
- **Mechanisms**: Iteration limits, error similarity detection, diff hashing

## Design Principles

1. **Stateless Agent, Stateful World** - Agent can be reset; progress persists in files/server
2. **Type-Safe Task Management** - Structured API over text file manipulation
3. **Graceful Degradation** - Works with or without advanced features
4. **Educational Focus** - Code should be readable and well-documented

## File-Based State (Fallback)

For simpler deployments, the system supports file-based state:
- `PROMPT.md` - Master instructions
- `tasks.json` or `@fix_plan.md` - Task queue
- Git history - External memory

## Decision Log

See `decisions.md` for architectural decision records.
