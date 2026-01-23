# Ralph Loop Skill 🔄

> A Claude Code skill that implements the Ralph Wiggum autonomous loop methodology.

## What Is This?

This is a **Claude Code skill** - instructions that modify how Claude behaves within Claude Code. When activated, Claude gains the ability to persistently loop through tasks until they're all complete.

## Quick Start

### Installation

1. **Copy the skill folder** to your Claude Code skills directory:

```bash
# Find your Claude Code skills location
# Usually: ~/.claude/skills/ or specified in settings

# Copy the skill
cp -r tier2-ralph-skill ~/.claude/skills/ralph-loop
```

2. **Or use the /skill command** in Claude Code:

```
/skill install /path/to/tier2-ralph-skill
```

### Usage

```
/ralph add Write a function to validate email addresses
/ralph add Add unit tests for the email validator
/ralph add Update README with email validator docs
/ralph
```

Claude will loop through all tasks until complete.

## Commands

| Command | Description |
|---------|-------------|
| `/ralph` | Start processing pending tasks |
| `/ralph add <task>` | Add a new task to the queue |
| `/ralph status` | Show task statistics |
| `/ralph list` | List all tasks with their status |
| `/ralph reset <id>` | Reset a failed task to pending |

## How It Works

```
┌──────────────────────────────────────────────────────────────┐
│                     THE RALPH LOOP                           │
│                                                              │
│   /ralph add ──▶ ralph-tasks.json ──▶ /ralph ──▶ LOOP       │
│                                              │               │
│                                              ▼               │
│                                    ┌──────────────────┐      │
│                                    │  Get next task   │      │
│                                    └────────┬─────────┘      │
│                                             │                │
│                                             ▼                │
│                                    ┌──────────────────┐      │
│                                    │  Execute task    │      │
│                                    │  (tools, code)   │      │
│                                    └────────┬─────────┘      │
│                                             │                │
│                                             ▼                │
│                                    ┌──────────────────┐      │
│                                    │  Verify result   │      │
│                                    └────────┬─────────┘      │
│                                             │                │
│                              ┌──────────────┴──────────────┐ │
│                              ▼                             ▼ │
│                        ┌──────────┐                ┌──────────┐
│                        │ Complete │                │  Retry   │
│                        └────┬─────┘                └────┬─────┘
│                             │                           │     │
│                             └───────────┬───────────────┘     │
│                                         │                     │
│                                         ▼                     │
│                                  More pending?                │
│                                    │      │                   │
│                                   Yes     No                  │
│                                    │      │                   │
│                                    ▼      ▼                   │
│                                  LOOP   DONE!                 │
└──────────────────────────────────────────────────────────────┘
```

## Task File

Tasks are stored in `ralph-tasks.json`:

```json
{
  "tasks": [
    {
      "id": "1",
      "description": "Write email validator",
      "status": "completed",
      "attempts": 1,
      "result": "Created email_validator.py"
    },
    {
      "id": "2",
      "description": "Add unit tests",
      "status": "pending",
      "attempts": 0
    }
  ]
}
```

## Configuration (Optional)

Create `.ralph-config` in your project root:

```yaml
max_iterations: 50      # Stop after 50 loop iterations
max_task_attempts: 3    # Max retries per task
task_file: ralph-tasks.json
verbose: true
```

## Comparison with Other Tiers

| Feature | Tier 0 | Tier 1 | Tier 2 (This) | Tier 3 |
|---------|--------|--------|---------------|--------|
| Interface | Python CLI | Python CLI | Claude Code skill | MCP Server |
| Task Storage | .txt | .json | .json | MCP resources |
| Tool Calling | No | Yes | Yes (via Claude) | Yes |
| Verification | No | Confidence | Claude judgment | Programmatic |
| Installation | pip | pip | Skill folder | MCP config |

## Why a Skill?

Skills are the easiest way to extend Claude Code:

- **No server required** - Just instruction files
- **Project portable** - Copy to any project
- **Instant activation** - Use immediately with `/ralph`
- **Claude-native** - Uses Claude's existing capabilities

## The Philosophy

```
Success = Imperfect AI × Persistent Loop × External Verification
```

Don't aim for perfection. Loop persistently until the job is done.

## Files in This Skill

```
tier2-ralph-skill/
├── SKILL.md              # Main skill instructions (required)
├── README.md             # This file
├── sample.ralph-config   # Example configuration
└── references/
    └── ralph-methodology.md  # Background on the approach
```

## Known Limitations

This skill is **instructional documentation** that Claude follows, not executable code:

1. **Commands are interpreted, not wired** - `/ralph`, `/ralph add`, etc. are patterns Claude recognizes and acts on. There's no automatic command handler. Claude reads SKILL.md and follows its instructions using standard tools (file editing, bash, etc.).

2. **"Project root" is context-dependent** - The task file location (`ralph-tasks.json`) depends on Claude's current working directory. In WSL vs Windows vs different repo structures, "root" may differ.

3. **"Same error 3 times" isn't tracked** - The circuit breaker rule mentions stopping on repeated errors, but the JSON schema doesn't include error history. This relies on Claude's judgment during the session.

4. **Verification is Claude's judgment** - Unlike Tier 3/4 which have programmatic confidence scores, Tier 2 relies on Claude assessing whether a task succeeded.

For production reliability, consider Tier 3 (MCP Server) or Tier 4 (Orchestrator) which have explicit schemas and programmatic verification.

## Troubleshooting

**Skill not found?**
- Ensure SKILL.md is in the skill folder
- Check your Claude Code skills path

**Tasks not persisting?**
- Check that ralph-tasks.json is being created
- Verify write permissions in project directory

**Loop runs forever?**
- Circuit breaker should stop at 50 iterations
- Use `/ralph status` to check progress

---

*Part of the [8me](https://github.com/fbratten/8me) autonomous loop toolkit & Adaptivearts.ai™ initiative*
