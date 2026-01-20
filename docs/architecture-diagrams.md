# 8me Architecture Diagrams

Visual diagrams explaining the Ralph Wiggum methodology and tier architecture.

## The Core Loop

The fundamental pattern that all tiers implement:

```
┌─────────────────────────────────────────────────────────────┐
│                    THE RALPH LOOP                           │
│                                                             │
│    ┌──────────┐     ┌──────────┐     ┌──────────┐         │
│    │  GET     │     │ EXECUTE  │     │  VERIFY  │         │
│    │  TASK    │────►│  TASK    │────►│  RESULT  │         │
│    └──────────┘     └──────────┘     └────┬─────┘         │
│         ▲                                  │               │
│         │           ┌──────────┐          │               │
│         │           │  RETRY   │◄─────────┤ Low           │
│         │           │  WITH    │  confidence              │
│         │           │ FEEDBACK │                          │
│         │           └────┬─────┘          │               │
│         │                │                │               │
│         │                ▼                ▼ High          │
│    ┌────┴─────┐     ┌──────────┐     ┌──────────┐        │
│    │  MORE    │◄────│  FAIL    │     │ COMPLETE │        │
│    │  TASKS?  │     │  TASK    │     │  TASK    │        │
│    └──────────┘     └──────────┘     └──────────┘        │
│         │                                                  │
│         │ No                                               │
│         ▼                                                  │
│    ┌──────────┐                                           │
│    │   DONE   │                                           │
│    └──────────┘                                           │
└─────────────────────────────────────────────────────────────┘
```

## Tier Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           8me TIER ARCHITECTURE                          │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  TIER 0                    TIER 1                    TIER 2             │
│  ┌─────────────┐          ┌─────────────┐          ┌─────────────┐     │
│  │ Hello World │          │ Ralph Loop  │          │ Claude Code │     │
│  │   Script    │          │   Script    │          │    Skill    │     │
│  │             │          │             │          │             │     │
│  │ • 90 lines  │          │ • Full loop │          │ • SKILL.md  │     │
│  │ • Text file │          │ • JSON tasks│          │ • /ralph    │     │
│  │ • Direct API│          │ • Tools     │          │ • /tasks    │     │
│  │             │          │ • Verify    │          │ • /loop     │     │
│  └─────────────┘          └─────────────┘          └─────────────┘     │
│        │                        │                        │              │
│        └────────────────────────┼────────────────────────┘              │
│                                 │                                        │
│                                 ▼                                        │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                         TIER 3: MCP SERVER                       │   │
│  │  ┌─────────────────────┐         ┌─────────────────────┐        │   │
│  │  │    Python Server    │         │  TypeScript Server  │        │   │
│  │  │                     │         │                     │        │   │
│  │  │ Resources:          │         │ Resources:          │        │   │
│  │  │ • task://queue      │         │ • task://queue      │        │   │
│  │  │ • task://current    │         │ • task://current    │        │   │
│  │  │ • task://stats      │         │ • task://stats      │        │   │
│  │  │                     │         │                     │        │   │
│  │  │ Tools:              │         │ Tools:              │        │   │
│  │  │ • add_task          │         │ • add_task          │        │   │
│  │  │ • complete_task     │         │ • complete_task     │        │   │
│  │  │ • fail_task         │         │ • fail_task         │        │   │
│  │  │ • get_next_task     │         │ • get_next_task     │        │   │
│  │  └─────────────────────┘         └─────────────────────┘        │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                 │                                        │
│                                 ▼                                        │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                    TIER 4: ORCHESTRATOR CLIENT                   │   │
│  │                                                                  │   │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐  │   │
│  │  │  TaskSource  │  │   Executor   │  │   Circuit Breaker    │  │   │
│  │  │  (Pluggable) │  │   (Claude)   │  │   (Safety)           │  │   │
│  │  └──────────────┘  └──────────────┘  └──────────────────────┘  │   │
│  │         │                 │                     │               │   │
│  │         └─────────────────┼─────────────────────┘               │   │
│  │                           ▼                                     │   │
│  │                    ┌──────────────┐                            │   │
│  │                    │  Main Loop   │                            │   │
│  │                    └──────────────┘                            │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

## MCP Server Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         MCP SERVER (TIER 3)                              │
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                         MCP Protocol                             │   │
│  │  ┌─────────────────────────┐  ┌─────────────────────────────┐  │   │
│  │  │       RESOURCES         │  │          TOOLS              │  │   │
│  │  │      (Read-Only)        │  │        (Actions)            │  │   │
│  │  │                         │  │                             │  │   │
│  │  │  task://queue           │  │  add_task(description)      │  │   │
│  │  │  ├─ All tasks + status  │  │  ├─ Create new task         │  │   │
│  │  │  └─ Markdown formatted  │  │  └─ Returns task ID         │  │   │
│  │  │                         │  │                             │  │   │
│  │  │  task://current         │  │  start_task(id)             │  │   │
│  │  │  ├─ In-progress task    │  │  ├─ Mark in_progress        │  │   │
│  │  │  └─ Or "none active"    │  │  └─ Increment attempts      │  │   │
│  │  │                         │  │                             │  │   │
│  │  │  task://stats           │  │  complete_task(id, result)  │  │   │
│  │  │  ├─ Task counts         │  │  ├─ Mark completed          │  │   │
│  │  │  └─ Completion rate     │  │  └─ Store result            │  │   │
│  │  │                         │  │                             │  │   │
│  │  └─────────────────────────┘  │  fail_task(id, error)       │  │   │
│  │                               │  ├─ Record error            │  │   │
│  │                               │  └─ Retry or fail           │  │   │
│  │                               │                             │  │   │
│  │                               │  get_next_task()            │  │   │
│  │                               │  └─ Next pending task       │  │   │
│  │                               └─────────────────────────────┘  │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                    │                                     │
│                                    ▼                                     │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                         TASK STORE                               │   │
│  │                                                                  │   │
│  │  ralph-tasks.json                                               │   │
│  │  ┌───────────────────────────────────────────────────────────┐  │   │
│  │  │ {                                                         │  │   │
│  │  │   "tasks": [                                              │  │   │
│  │  │     { "id": "1", "status": "pending", ... },             │  │   │
│  │  │     { "id": "2", "status": "completed", ... }            │  │   │
│  │  │   ],                                                      │  │   │
│  │  │   "metadata": { "created": "...", "last_updated": "..." } │  │   │
│  │  │ }                                                         │  │   │
│  │  └───────────────────────────────────────────────────────────┘  │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

## Task State Machine

```
                    ┌─────────────────────────────────────┐
                    │           TASK LIFECYCLE            │
                    └─────────────────────────────────────┘

                              ┌─────────┐
                              │ PENDING │◄──────────────────┐
                              └────┬────┘                   │
                                   │                        │
                                   │ start_task()           │ retry
                                   ▼                        │ (attempts < max)
                           ┌─────────────┐                  │
                           │ IN_PROGRESS │──────────────────┤
                           └──────┬──────┘                  │
                                  │                         │
                    ┌─────────────┼─────────────┐          │
                    │             │             │          │
                    ▼             │             ▼          │
             ┌───────────┐       │      ┌──────────┐      │
             │ COMPLETED │       │      │  FAILED  │──────┘
             └───────────┘       │      └──────────┘
                                 │             │
                                 │             │ (attempts >= max)
                                 │             ▼
                                 │      ┌──────────────┐
                                 │      │  PERMANENTLY │
                                 │      │    FAILED    │
                                 │      └──────────────┘
                                 │
                                 └─► Low confidence?
                                     Retry with feedback
```

## Orchestrator Client Architecture (Tier 4)

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      ORCHESTRATOR CLIENT (TIER 4)                        │
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │                        MAIN LOOP                                 │   │
│  │                                                                  │   │
│  │   while not circuit_breaker.is_tripped():                       │   │
│  │       task = task_source.get_next()                             │   │
│  │       if task is None: break  # All done                        │   │
│  │                                                                  │   │
│  │       result = executor.execute(task)                           │   │
│  │                                                                  │   │
│  │       if result.confidence >= threshold:                        │   │
│  │           task_source.complete(task.id, result)                 │   │
│  │       else:                                                      │   │
│  │           task_source.fail(task.id, "low confidence")           │   │
│  │                                                                  │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
│  ┌───────────────┐  ┌───────────────┐  ┌─────────────────────────┐    │
│  │  TASK SOURCE  │  │   EXECUTOR    │  │    CIRCUIT BREAKER      │    │
│  │  (Interface)  │  │   (Claude)    │  │       (Safety)          │    │
│  ├───────────────┤  ├───────────────┤  ├─────────────────────────┤    │
│  │               │  │               │  │                         │    │
│  │ get_next()    │  │ Tools:        │  │ • Max iterations: 50    │    │
│  │ start()       │  │ • submit_     │  │ • Max consecutive       │    │
│  │ complete()    │  │   result      │  │   failures: 5           │    │
│  │ fail()        │  │ • report_     │  │ • Trip reason tracking  │    │
│  │ get_stats()   │  │   failure     │  │                         │    │
│  │               │  │               │  │                         │    │
│  └───────┬───────┘  └───────────────┘  └─────────────────────────┘    │
│          │                                                             │
│          │  Implementations:                                           │
│          │                                                             │
│          ├─► JsonTaskSource (local file)                              │
│          │                                                             │
│          └─► McpTaskSource (MCP server) [extensible]                  │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

## Dual Repository Strategy

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      REPOSITORY ARCHITECTURE                             │
│                                                                          │
│   ┌─────────────────────────────┐    ┌─────────────────────────────┐   │
│   │     8me (Private Dev)       │    │  8me-showcase (Public)      │   │
│   │     github.com/fbratten/8me │    │  github.com/fbratten/       │   │
│   │                             │    │        8me-showcase         │   │
│   ├─────────────────────────────┤    ├─────────────────────────────┤   │
│   │                             │    │                             │   │
│   │  src/                       │    │  labs/                      │   │
│   │  ├── tier0-hello-world/    │◄───┼─ "Get the code" links      │   │
│   │  ├── tier1-ralph-loop/     │    │                             │   │
│   │  ├── tier2-ralph-skill/    │    │  01-first-loop.md          │   │
│   │  ├── tier3-mcp-server/     │    │  02-external-state.md      │   │
│   │  ├── tier3-mcp-server-ts/  │    │  ...                        │   │
│   │  ├── tier3.5-orchestration/│    │  15-end-to-end.md          │   │
│   │  └── tier4-orchestrator/   │    │                             │   │
│   │                             │    │  docs/                      │   │
│   │  ai-memory/                 │    │  ├── tutorials/            │   │
│   │  KB/                        │    │  └── concepts/             │   │
│   │  docs/                      │    │                             │   │
│   │                             │────►  README links to labs      │   │
│   │  CLAUDE.md                  │    │                             │   │
│   │  NEXT.md                    │    │  _config.yml (Jekyll)      │   │
│   │                             │    │  index.md (Landing page)   │   │
│   └─────────────────────────────┘    └─────────────────────────────┘   │
│                                                                          │
│   Code lives in ONE place (8me) - showcase has "text content" copies    │
│   for reading, with links back to the source                            │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

## Mermaid Diagrams

For GitHub rendering, here are Mermaid versions:

### Core Loop (Mermaid)

```mermaid
flowchart TD
    A[Get Task] --> B[Execute Task]
    B --> C{Verify Result}
    C -->|High Confidence| D[Complete Task]
    C -->|Low Confidence| E[Retry with Feedback]
    E --> B
    C -->|Failed| F{Retryable?}
    F -->|Yes, attempts < max| E
    F -->|No| G[Fail Task]
    D --> H{More Tasks?}
    G --> H
    H -->|Yes| A
    H -->|No| I[Done]
```

### Task States (Mermaid)

```mermaid
stateDiagram-v2
    [*] --> pending: add_task()
    pending --> in_progress: start_task()
    in_progress --> completed: complete_task()
    in_progress --> pending: retry (low confidence)
    in_progress --> failed: fail_task() + max attempts
    failed --> pending: reset_task()
    completed --> [*]
    failed --> [*]
```

### Tier Dependencies (Mermaid)

```mermaid
flowchart BT
    T0[Tier 0: Hello World] --> T1[Tier 1: Ralph Loop]
    T1 --> T2[Tier 2: Claude Code Skill]
    T1 --> T3[Tier 3: MCP Server]
    T3 --> T4[Tier 4: Orchestrator Client]
    T2 -.-> T3
    T3 -.-> T2

    subgraph "Educational"
        T35[Tier 3.5: Concepts]
        T55[Tier 5.5: Labs]
    end

    T3 --> T35
    T35 --> T55
```

---

*These diagrams can be embedded in README files or rendered on GitHub Pages.*
