---
name: ralph-loop
description: Implements the "Ralph Wiggum" autonomous loop methodology for persistent task completion. When activated, Claude reads tasks from a file, executes them one by one, verifies completion, and loops until all tasks are done. Use `/ralph` to start the loop, `/ralph add <task>` to add tasks, or `/ralph status` to check progress.
---

# Ralph Loop Skill

Execute tasks persistently using the Ralph Wiggum methodology: *loop until the job is done*.

## Philosophy

> Success = Imperfect AI × Persistent Loop × External Verification

Don't aim for perfection on the first shot. Iterate, verify, repeat.

## Quick Commands

| Command | Action |
|---------|--------|
| `/ralph` | Start the loop (process all pending tasks) |
| `/ralph add <task>` | Add a task to the queue |
| `/ralph status` | Show task statistics |
| `/ralph reset <id>` | Reset a failed task to pending |
| `/ralph list` | List all tasks with status |

## Task File Format

Tasks are stored in `ralph-tasks.json` in the project root:

```json
{
  "tasks": [
    {
      "id": "1",
      "description": "Write unit tests for auth module",
      "status": "pending",
      "attempts": 0,
      "max_attempts": 3
    }
  ],
  "metadata": {
    "created": "2026-01-19T00:00:00",
    "last_updated": "2026-01-19T00:00:00"
  }
}
```

If no task file exists, create one when `/ralph add` is used.

## The Loop Algorithm

When `/ralph` is invoked:

```
1. LOAD tasks from ralph-tasks.json
2. FIND next task with status="pending"
3. IF no pending tasks → report "All done!" and EXIT
4. MARK task as "in_progress", increment attempts
5. EXECUTE the task (use appropriate tools)
6. VERIFY completion:
   - Did the task succeed?
   - Can you confirm the result?
7. IF verified:
   - MARK task as "completed" with result
   - GOTO step 2
8. IF failed and attempts < max_attempts:
   - RESET to "pending"
   - GOTO step 2
9. IF failed and attempts >= max_attempts:
   - MARK as "failed" with error
   - GOTO step 2
10. CIRCUIT BREAKER: Stop after 50 iterations total
```

## Execution Guidelines

When executing a task:

1. **Read the task description carefully**
2. **Use appropriate tools** - file editing, bash commands, web search, etc.
3. **Verify your work** - check files exist, tests pass, output is correct
4. **Be honest about confidence** - if unsure, mark as needing retry

## Verification Criteria

A task is "verified complete" when:

- **Code tasks**: File exists, syntax is valid, tests pass (if applicable)
- **Research tasks**: Information was found and documented
- **Fix tasks**: The bug no longer reproduces
- **Write tasks**: Content was created and saved

If you cannot verify, mark as failed with a clear reason.

## Circuit Breaker Rules

Stop the loop immediately if:

1. **50 total iterations reached** - prevent runaway loops
2. **Same error 3 times in a row** - likely systemic issue
3. **Task fails max_attempts times** - move on, mark failed

## Task Status Transitions

```
                    ┌─────────────────┐
                    │     pending     │
                    └────────┬────────┘
                             │ start
                             ▼
                    ┌─────────────────┐
              ┌────▶│   in_progress   │◀────┐
              │     └────────┬────────┘     │
              │              │              │
              │    ┌─────────┴─────────┐    │
              │    ▼                   ▼    │
        ┌──────────────┐       ┌───────────┐
        │  completed   │       │  failed   │
        └──────────────┘       └─────┬─────┘
                                     │
                                     │ /ralph reset <id>
                                     ▼
                              back to pending
```

## Example Session

```
User: /ralph add Write a function that reverses a string
Claude: ✓ Added task #1: "Write a function that reverses a string"

User: /ralph add Write unit tests for the reverse function
Claude: ✓ Added task #2: "Write unit tests for the reverse function"

User: /ralph
Claude: 🔄 Ralph Loop starting...

📋 Task 1: Write a function that reverses a string
   Attempt 1/3
   [Creates reverse.py with function]
   ✅ Task 1 COMPLETE - Created reverse.py with reverse_string()

📋 Task 2: Write unit tests for the reverse function
   Attempt 1/3
   [Creates test_reverse.py with tests]
   [Runs tests]
   ✅ Task 2 COMPLETE - Created test_reverse.py, all tests pass

✅ ALL TASKS COMPLETE! (2/2 done in 2 iterations)
```

## Integration with Existing Workflow

This skill works alongside your normal Claude Code workflow:

- **Not in ralph mode?** Claude works normally
- **In ralph mode?** Claude follows the loop algorithm
- **Can exit anytime** - just work on something else

## Configuration (Optional)

Create `.ralph-config` in project root:

```yaml
# .ralph-config
max_iterations: 50      # total loop limit
max_task_attempts: 3    # retries per task
task_file: ralph-tasks.json  # task storage location
auto_verify: true       # attempt automatic verification
verbose: true           # detailed progress output
```

## References

See [references/ralph-methodology.md](references/ralph-methodology.md) for background on the Ralph Wiggum approach.

## Tips for Effective Tasks

**Good tasks:**
- "Add input validation to the signup form"
- "Fix the null pointer exception in UserService.java:47"
- "Write a README for the auth module"

**Tasks that may need clarification:**
- "Make the code better" (too vague)
- "Fix all the bugs" (unbounded)
- "Refactor everything" (no clear done state)

The more specific the task, the easier to verify completion.
