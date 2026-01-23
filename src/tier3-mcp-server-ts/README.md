# Ralph Workflow MCP Server (TypeScript)

A Model Context Protocol (MCP) server implementing the Ralph Wiggum autonomous loop methodology.

> "Loop persistently until the job is done."

## Features

- **Resources**: Read-only views of task data
  - `task://queue` - All tasks with status
  - `task://current` - Currently executing task
  - `task://stats` - Queue statistics

- **Tools**: Actions to manage tasks
  - `add_task` - Add a new task
  - `start_task` - Begin working on a task
  - `complete_task` - Mark task as done
  - `fail_task` - Record task failure
  - `reset_task` - Reset failed task
  - `get_next_task` - Get next pending task
  - `clear_completed` - Remove completed tasks

## Installation

### From npm (when published)

```bash
npm install -g ralph-mcp-server
```

### From source

```bash
cd src/tier3-mcp-server-ts
npm install
npm run build
```

## Usage

### With Claude Desktop

Add to your Claude Desktop configuration:

**macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
**Linux**: `~/.config/claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "ralph-workflow": {
      "command": "node",
      "args": ["/path/to/ralph-mcp-server-ts/dist/index.js"]
    }
  }
}
```

Or if installed globally:

```json
{
  "mcpServers": {
    "ralph-workflow": {
      "command": "ralph-mcp"
    }
  }
}
```

### Environment Variables

- `RALPH_TASK_FILE` - Path to task JSON file (default: `ralph-tasks.json`)

```json
{
  "mcpServers": {
    "ralph-workflow": {
      "command": "ralph-mcp",
      "env": {
        "RALPH_TASK_FILE": "/path/to/my-tasks.json"
      }
    }
  }
}
```

### Development

```bash
# Run in development mode
npm run dev

# Build for production
npm run build

# Run production build
npm start
```

## Task File Format

Tasks are stored in a JSON file:

```json
{
  "tasks": [
    {
      "id": "1",
      "description": "Write a haiku about loops",
      "status": "pending",
      "attempts": 0,
      "maxAttempts": 3,
      "result": null,
      "error": null,
      "createdAt": "2026-01-19T00:00:00.000Z",
      "updatedAt": "2026-01-19T00:00:00.000Z",
      "completedAt": null
    }
  ],
  "metadata": {
    "created": "2026-01-19T00:00:00.000Z",
    "lastUpdated": "2026-01-19T00:00:00.000Z"
  }
}
```

## Task Status Flow

```
pending → in_progress → completed
    ↑         ↓
    └── failed (can retry if attempts < maxAttempts)
```

## Example Interaction

```
User: Add a task to write documentation

Claude: [Uses add_task tool]
✓ Added task #1: write documentation

User: What's in my task queue?

Claude: [Reads task://queue resource]
# Task Queue
⏳ **1**: write documentation
   Status: pending | Attempts: 0/3

User: Start working on task 1

Claude: [Uses start_task tool]
🔄 Started task #1: write documentation (attempt 1/3)

User: Mark it complete

Claude: [Uses complete_task tool]
✅ Completed task #1: write documentation
```

## Related

- [Python MCP Server](../tier3-mcp-server/) - Python implementation
- [Ralph Skill](../tier2-ralph-skill/) - Claude Code skill
- [Ralph Loop](../tier1-ralph-loop/) - Standalone script

## License

MIT

---

*Part of the [8me](https://github.com/fbratten/8me) autonomous loop toolkit & Adaptivearts.ai™ initiative*
