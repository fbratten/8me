# Minna Memory Showcase

> Cross-session persistence for AI agents

## Overview

Minna Memory (part of mem-system-lite-mcp) provides persistent storage for AI agents across sessions. Unlike conversation history that's lost between sessions, Minna Memory persists as a SQLite database.

## Why Memory Matters for Orchestration

```
┌─────────────────────────────────────────────────────────┐
│                 Session Continuity Problem              │
├─────────────────────────────────────────────────────────┤
│                                                         │
│   Session 1          Session 2          Session 3      │
│   ┌─────────┐       ┌─────────┐       ┌─────────┐      │
│   │ Context │       │ ??????? │       │ ??????? │      │
│   │ Built   │       │ Lost!   │       │ Lost!   │      │
│   └─────────┘       └─────────┘       └─────────┘      │
│                                                         │
│   Without Memory: Each session starts fresh            │
│   Agent forgets: preferences, progress, patterns       │
│                                                         │
├─────────────────────────────────────────────────────────┤
│                 With Minna Memory                       │
├─────────────────────────────────────────────────────────┤
│                                                         │
│   Session 1          Session 2          Session 3      │
│   ┌─────────┐       ┌─────────┐       ┌─────────┐      │
│   │ Context │──────►│ Context │──────►│ Context │      │
│   │ + Store │       │ + Recall│       │ + Recall│      │
│   └─────────┘       └─────────┘       └─────────┘      │
│        │                 ▲                 ▲           │
│        └─────────────────┴─────────────────┘           │
│                    minna.db (SQLite)                    │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

## Core Concepts

### Entity-Attribute-Value Model

Minna uses a flexible EAV (Entity-Attribute-Value) model:

```
┌──────────────────────────────────────────────────────────┐
│                    Memory Model                          │
├──────────────────────────────────────────────────────────┤
│                                                          │
│   ENTITY (what)     ATTRIBUTE (aspect)    VALUE (data)   │
│   ─────────────     ────────────────      ────────────   │
│   "8me"             "purpose"             "Loop toolkit" │
│   "8me"             "tier1_status"        "COMPLETE"     │
│   "user"            "prefers"             "dark mode"    │
│   "project-x"       "error_pattern"       "Auth fails"   │
│                                                          │
│   + Relationships: entity ──relation──► entity           │
│     "user" ──works_on──► "8me"                          │
│                                                          │
└──────────────────────────────────────────────────────────┘
```

### Storage Structure

```python
# Entities Table
entities = [
    {"id": 1, "name": "8me", "type": "project", "aliases": []},
    {"id": 2, "name": "user", "type": "person", "aliases": ["dev"]},
]

# Memories Table
memories = [
    {
        "id": 1,
        "entity_id": 1,
        "attribute": "purpose",
        "value": "Multi-tiered Ralph Wiggum autonomous loop toolkit",
        "confidence": 1.0,
        "source": "project-init",
        "created_at": "2026-01-18 23:29:09",
        "verified_at": "2026-01-18 23:29:09"
    },
    # ...
]

# Relationships Table
relationships = [
    {"from_entity": 2, "to_entity": 1, "rel_type": "works_on"},
]
```

## High Portability

One of Minna Memory's key features is **extreme portability**:

### Single File = Complete State

```
project/
└── .spine/
    └── minna.db    ← Contains ALL memory
                       - Entities
                       - Memories
                       - Relationships
                       - Preferences
                       - Session summaries
```

### Portability Benefits

| Scenario | How Minna Helps |
|----------|-----------------|
| **Move to new machine** | Copy one SQLite file |
| **Share with teammate** | Send the .db file |
| **Backup/restore** | Standard file backup |
| **Version control** | Can commit .db snapshots |
| **Multi-project** | Each project has own .db |

### Pseudo-code: Project Migration

```python
def migrate_project(source_path, dest_path):
    """
    Migrate project with memory intact.
    """
    # Copy project files
    shutil.copytree(source_path, dest_path)

    # Memory comes along automatically!
    # .spine/minna.db is just a file

    # Verify memory
    memory = MinnaMemory(f"{dest_path}/.spine/minna.db")
    entities = memory.find_entities()
    print(f"Migrated {len(entities)} entities")
```

## API Usage

### Basic Operations

```python
from minna_memory import MinnaMemory

memory = MinnaMemory(".spine/minna.db")

# === ENTITIES ===

# Add entity
memory.add_entity(
    name="my-project",
    entity_type="project",
    aliases=["proj", "mp"]
)

# Get entity
entity = memory.get_entity("my-project")

# Find entities
projects = memory.find_entities(entity_type="project")

# === MEMORIES ===

# Store memory
memory.store(
    entity="my-project",
    attribute="status",
    value="In development",
    confidence=1.0,
    source="session-2026-01-19"
)

# Recall memories
memories = memory.recall(entity="my-project")
# or
status = memory.recall(entity="my-project", attribute="status")

# Search across all memories
results = memory.search("development")

# === RELATIONSHIPS ===

# Create relationship
memory.relate(
    from_entity="user",
    to_entity="my-project",
    rel_type="works_on"
)

# Get related entities
related = memory.get_related(
    entity="user",
    rel_type="works_on"
)

# === PREFERENCES ===

# Set preference
memory.set_preference(
    category="code_style",
    key="indent",
    value="spaces"
)

# Get preference
indent = memory.set_preference(
    category="code_style",
    key="indent"
)  # Returns "spaces" if no value provided

# Get all preferences
prefs = memory.get_preferences(category="code_style")
```

### Confidence Decay

Memories decay over time unless verified:

```python
# Initial confidence: 1.0
# After 90 days without verification: ~0.5 (half-life)

# Recall with decay calculation
memories = memory.recall(
    entity="my-project",
    include_decay=True,
    half_life_days=90
)

for mem in memories:
    print(f"{mem['attribute']}: {mem['value']}")
    print(f"  Original confidence: {mem['confidence']}")
    print(f"  Effective confidence: {mem['effective_confidence']}")

# Verify to reset decay
memory.verify(memory_id=123)  # Resets verified_at to now
```

### Conflict Detection

Detect contradictions in stored memories:

```python
# Check for conflicts
conflicts = memory.detect_conflicts(entity="my-project")

for conflict in conflicts:
    print(f"Conflict on {conflict['attribute']}:")
    for mem in conflict['memories']:
        print(f"  - {mem['value']} (confidence: {mem['confidence']})")
```

## Use Cases for Orchestration

### 1. Progress Tracking

```python
def orchestration_loop(task):
    # Check if we've worked on this before
    previous = memory.recall(
        entity=task.id,
        attribute="progress"
    )

    if previous:
        # Resume from where we left off
        start_from = previous[0]["value"]
    else:
        start_from = "beginning"

    # ... do work ...

    # Store progress
    memory.store(
        entity=task.id,
        attribute="progress",
        value=current_state,
        source="orchestration"
    )
```

### 2. Error Pattern Learning

```python
def handle_error(error, context):
    # Check if we've seen this error before
    similar = memory.search(error.message)

    if similar:
        # Apply known fix
        fix = similar[0]["value"]
        return apply_fix(fix)

    # ... try to fix ...

    # Store the pattern for next time
    memory.store(
        entity=context.project,
        attribute="error_fix",
        value=f"Error: {error.message} | Fix: {fix_applied}",
        source="error-handler"
    )
```

### 3. User Preferences

```python
def format_output(result):
    # Check user preferences
    verbosity = memory.set_preference("output", "verbosity")
    format_style = memory.set_preference("output", "format")

    if verbosity == "minimal":
        return result.summary
    elif format_style == "markdown":
        return result.to_markdown()
    else:
        return result.to_text()
```

### 4. Cross-Session Context

```python
def start_session(project_name):
    # Get project context
    project = memory.get_entity(project_name)
    memories = memory.recall(entity=project_name)

    # Build context from memory
    context = {
        "project": project,
        "status": get_memory(memories, "status"),
        "recent_work": get_memory(memories, "last_session"),
        "known_issues": get_memory(memories, "issues"),
    }

    return context

def end_session(project_name, summary):
    # Store session summary
    memory.store(
        entity=project_name,
        attribute="last_session",
        value=summary,
        source="session-end"
    )

    # Store session summary for retrieval
    memory.summarize_session(
        session_id=f"session-{today()}",
        summary=summary,
        entity_ids=[get_entity_id(project_name)]
    )
```

## Edge Cases and Limitations

### 1. Memory Bloat

**Problem:** Over time, memory accumulates stale data.

**Solution:** Periodic cleanup based on confidence decay:

```python
def cleanup_stale_memories(min_confidence=0.3):
    """Remove memories with low effective confidence"""
    all_memories = memory.recall(include_decay=True)

    for mem in all_memories:
        if mem["effective_confidence"] < min_confidence:
            # Archive or delete
            archive_memory(mem)
```

### 2. Conflicting Information

**Problem:** Different sessions store contradictory information.

**Solution:** Use conflict detection and resolution:

```python
def resolve_conflicts(entity):
    conflicts = memory.detect_conflicts(entity=entity)

    for conflict in conflicts:
        # Keep most recent or highest confidence
        memories = sorted(
            conflict["memories"],
            key=lambda m: (m["confidence"], m["created_at"]),
            reverse=True
        )

        # Keep first, deprecate others
        keep = memories[0]
        for deprecate in memories[1:]:
            memory.store(
                entity=entity,
                attribute=f"deprecated_{deprecate['attribute']}",
                value=deprecate["value"],
                confidence=0.1
            )
```

### 3. Entity Proliferation

**Problem:** Too many entities make finding things hard.

**Solution:** Use entity types and relationships for organization:

```python
# Group related entities
memory.add_entity("frontend", "component")
memory.add_entity("backend", "component")
memory.add_entity("my-app", "project")

# Connect them
memory.relate("my-app", "frontend", "contains")
memory.relate("my-app", "backend", "contains")

# Query by relationship
components = memory.get_related("my-app", rel_type="contains")
```

### 4. Multi-Project Isolation

**Problem:** Need separate memory per project.

**Solution:** Each project has its own .db file:

```
project-a/.spine/minna.db  ← Project A memories only
project-b/.spine/minna.db  ← Project B memories only
```

### 5. Concurrent Access

**Problem:** Multiple agents writing simultaneously.

**Solution:** SQLite handles this, but be aware:
- Writes are serialized (one at a time)
- Heavy concurrent writes may slow down
- For high-concurrency, consider WAL mode

```python
# Enable WAL mode for better concurrent reads
import sqlite3
conn = sqlite3.connect(".spine/minna.db")
conn.execute("PRAGMA journal_mode=WAL")
```

## Best Practices

### DO

- ✅ Store semantic information (meaning, not raw data)
- ✅ Use consistent entity names
- ✅ Set appropriate confidence levels
- ✅ Include source information
- ✅ Verify memories that are still accurate
- ✅ Use relationships for complex connections

### DON'T

- ❌ Store large binary data
- ❌ Store sensitive credentials
- ❌ Forget to clean up stale memories
- ❌ Create duplicate entities
- ❌ Ignore conflict warnings

## Integration with Orchestration

```python
class MemoryAwareOrchestrator:
    """
    Orchestrator that uses Minna Memory for persistence.
    """

    def __init__(self, memory_path=".spine/minna.db"):
        self.memory = MinnaMemory(memory_path)

    def start_task(self, task):
        # Check for prior work
        prior = self.memory.recall(entity=task.id)
        if prior:
            return self.resume_task(task, prior)
        return self.begin_task(task)

    def complete_task(self, task, result):
        # Store completion
        self.memory.store(
            entity=task.id,
            attribute="status",
            value="completed"
        )
        self.memory.store(
            entity=task.id,
            attribute="result",
            value=result.summary
        )

    def fail_task(self, task, error):
        # Store failure pattern
        self.memory.store(
            entity=task.id,
            attribute="failure",
            value=str(error)
        )
        # Link to project for pattern detection
        self.memory.relate(
            from_entity=task.project,
            to_entity=task.id,
            rel_type="failed_task"
        )
```

---

## Summary

Minna Memory provides:

1. **Persistence**: Survives sessions
2. **Portability**: Single SQLite file
3. **Flexibility**: EAV model fits any data
4. **Decay**: Stale memories fade naturally
5. **Conflict Detection**: Finds contradictions
6. **Relationships**: Models complex connections

For orchestration, this means agents can:
- Remember previous work
- Learn from errors
- Track user preferences
- Maintain continuity across sessions

---

*This concludes Tier 3.5 - Orchestration Concepts. For working code, see Tiers 0-3.*
