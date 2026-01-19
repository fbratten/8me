#!/usr/bin/env node
/**
 * Ralph Workflow MCP Server - TypeScript Implementation
 *
 * A Model Context Protocol server implementing the Ralph Wiggum autonomous loop.
 * Provides resources and tools for task queue management.
 *
 * Resources:
 *   task://queue     - List of all tasks with status
 *   task://current   - Currently executing task (if any)
 *   task://stats     - Task statistics
 *
 * Tools:
 *   add_task         - Add a new task to the queue
 *   start_task       - Mark a task as in_progress
 *   complete_task    - Mark a task as completed with result
 *   fail_task        - Mark a task as failed with error
 *   reset_task       - Reset a failed task to pending
 *   get_next_task    - Get the next pending task
 *   clear_completed  - Remove all completed tasks
 *
 * For the AI nerds: This loop-until-done pattern was the common approach before
 * sophisticated orchestration frameworks. Sometimes the old ways persist because they work.
 */

import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import {
  CallToolRequestSchema,
  ListResourcesRequestSchema,
  ListToolsRequestSchema,
  ReadResourceRequestSchema,
} from "@modelcontextprotocol/sdk/types.js";
import { TaskStore } from "./task-store.js";
import { TaskStatus } from "./types.js";

// Get task file path from environment or use default
const TASK_FILE = process.env.RALPH_TASK_FILE || "ralph-tasks.json";
const store = new TaskStore(TASK_FILE);

// Create server instance
const server = new Server(
  {
    name: "ralph-workflow",
    version: "1.0.0",
  },
  {
    capabilities: {
      resources: {},
      tools: {},
    },
  }
);

// ============================================================================
// RESOURCES
// ============================================================================

server.setRequestHandler(ListResourcesRequestSchema, async () => {
  return {
    resources: [
      {
        uri: "task://queue",
        name: "Task Queue",
        description: "List of all tasks with their current status",
        mimeType: "text/markdown",
      },
      {
        uri: "task://current",
        name: "Current Task",
        description: "The currently executing task (if any)",
        mimeType: "text/markdown",
      },
      {
        uri: "task://stats",
        name: "Task Statistics",
        description: "Task queue statistics",
        mimeType: "text/markdown",
      },
    ],
  };
});

server.setRequestHandler(ReadResourceRequestSchema, async (request) => {
  const uri = request.params.uri;

  if (uri === "task://queue") {
    const tasks = store.getAllTasks();

    if (tasks.length === 0) {
      return {
        contents: [
          {
            uri,
            mimeType: "text/markdown",
            text: "No tasks in queue.",
          },
        ],
      };
    }

    const statusIcons: Record<TaskStatus, string> = {
      [TaskStatus.PENDING]: "\u23F3",
      [TaskStatus.IN_PROGRESS]: "\uD83D\uDD04",
      [TaskStatus.COMPLETED]: "\u2705",
      [TaskStatus.FAILED]: "\u274C",
    };

    let text = "# Task Queue\n\n";
    for (const task of tasks) {
      const icon = statusIcons[task.status] || "?";
      text += `${icon} **${task.id}**: ${task.description}\n`;
      text += `   Status: ${task.status} | Attempts: ${task.attempts}/${task.maxAttempts}\n`;
      if (task.result) {
        text += `   Result: ${task.result.slice(0, 100)}...\n`;
      }
      if (task.error) {
        text += `   Error: ${task.error.slice(0, 100)}...\n`;
      }
      text += "\n";
    }

    return {
      contents: [{ uri, mimeType: "text/markdown", text }],
    };
  }

  if (uri === "task://current") {
    const task = store.getCurrent();

    if (!task) {
      return {
        contents: [
          {
            uri,
            mimeType: "text/markdown",
            text: "No task currently in progress.",
          },
        ],
      };
    }

    const text = `# Current Task

**ID**: ${task.id}
**Description**: ${task.description}
**Status**: ${task.status}
**Attempts**: ${task.attempts}/${task.maxAttempts}
**Started**: ${task.updatedAt}
`;

    return {
      contents: [{ uri, mimeType: "text/markdown", text }],
    };
  }

  if (uri === "task://stats") {
    const stats = store.getStats();

    const text = `# Task Statistics

- **Total**: ${stats.total}
- **Pending**: ${stats.pending}
- **In Progress**: ${stats.inProgress}
- **Completed**: ${stats.completed}
- **Failed**: ${stats.failed}

Progress: ${stats.completed}/${stats.total} tasks complete
`;

    return {
      contents: [{ uri, mimeType: "text/markdown", text }],
    };
  }

  throw new Error(`Unknown resource: ${uri}`);
});

// ============================================================================
// TOOLS
// ============================================================================

server.setRequestHandler(ListToolsRequestSchema, async () => {
  return {
    tools: [
      {
        name: "add_task",
        description: "Add a new task to the queue",
        inputSchema: {
          type: "object",
          properties: {
            description: {
              type: "string",
              description: "What needs to be done",
            },
          },
          required: ["description"],
        },
      },
      {
        name: "start_task",
        description: "Mark a task as in_progress and increment attempt counter",
        inputSchema: {
          type: "object",
          properties: {
            task_id: {
              type: "string",
              description: "ID of the task to start",
            },
          },
          required: ["task_id"],
        },
      },
      {
        name: "complete_task",
        description: "Mark a task as successfully completed",
        inputSchema: {
          type: "object",
          properties: {
            task_id: {
              type: "string",
              description: "ID of the task to complete",
            },
            result: {
              type: "string",
              description: "The result or output of the task",
            },
          },
          required: ["task_id", "result"],
        },
      },
      {
        name: "fail_task",
        description: "Mark a task as failed",
        inputSchema: {
          type: "object",
          properties: {
            task_id: {
              type: "string",
              description: "ID of the task that failed",
            },
            error: {
              type: "string",
              description: "Description of what went wrong",
            },
            retryable: {
              type: "boolean",
              description:
                "Whether to reset to pending for retry (if attempts remain)",
              default: true,
            },
          },
          required: ["task_id", "error"],
        },
      },
      {
        name: "reset_task",
        description: "Reset a failed task back to pending for retry",
        inputSchema: {
          type: "object",
          properties: {
            task_id: {
              type: "string",
              description: "ID of the task to reset",
            },
          },
          required: ["task_id"],
        },
      },
      {
        name: "get_next_task",
        description: "Get the next pending task from the queue",
        inputSchema: {
          type: "object",
          properties: {},
        },
      },
      {
        name: "clear_completed",
        description: "Remove all completed tasks from the queue",
        inputSchema: {
          type: "object",
          properties: {},
        },
      },
    ],
  };
});

server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name, arguments: args } = request.params;

  switch (name) {
    case "add_task": {
      const description = args?.description as string;
      const task = store.addTask(description);
      return {
        content: [
          {
            type: "text",
            text: `\u2713 Added task #${task.id}: ${task.description}`,
          },
        ],
      };
    }

    case "start_task": {
      const taskId = args?.task_id as string;
      const task = store.getTask(taskId);

      if (!task) {
        return {
          content: [{ type: "text", text: `\u274C Task ${taskId} not found` }],
        };
      }

      if (task.status === TaskStatus.IN_PROGRESS) {
        return {
          content: [
            { type: "text", text: `\u26A0\uFE0F Task ${taskId} is already in progress` },
          ],
        };
      }

      if (task.status === TaskStatus.COMPLETED) {
        return {
          content: [
            { type: "text", text: `\u26A0\uFE0F Task ${taskId} is already completed` },
          ],
        };
      }

      task.status = TaskStatus.IN_PROGRESS;
      task.attempts += 1;
      store.updateTask(task);

      return {
        content: [
          {
            type: "text",
            text: `\uD83D\uDD04 Started task #${task.id}: ${task.description} (attempt ${task.attempts}/${task.maxAttempts})`,
          },
        ],
      };
    }

    case "complete_task": {
      const taskId = args?.task_id as string;
      const result = args?.result as string;
      const task = store.getTask(taskId);

      if (!task) {
        return {
          content: [{ type: "text", text: `\u274C Task ${taskId} not found` }],
        };
      }

      task.status = TaskStatus.COMPLETED;
      task.result = result;
      task.completedAt = new Date().toISOString();
      store.updateTask(task);

      return {
        content: [
          {
            type: "text",
            text: `\u2705 Completed task #${task.id}: ${task.description}`,
          },
        ],
      };
    }

    case "fail_task": {
      const taskId = args?.task_id as string;
      const error = args?.error as string;
      const retryable = (args?.retryable as boolean) ?? true;
      const task = store.getTask(taskId);

      if (!task) {
        return {
          content: [{ type: "text", text: `\u274C Task ${taskId} not found` }],
        };
      }

      task.error = error;

      if (retryable && task.attempts < task.maxAttempts) {
        task.status = TaskStatus.PENDING;
        store.updateTask(task);
        return {
          content: [
            {
              type: "text",
              text: `\u26A0\uFE0F Task #${task.id} failed: ${error}. Will retry (attempt ${task.attempts}/${task.maxAttempts})`,
            },
          ],
        };
      } else {
        task.status = TaskStatus.FAILED;
        task.completedAt = new Date().toISOString();
        store.updateTask(task);
        return {
          content: [
            {
              type: "text",
              text: `\u274C Task #${task.id} failed permanently: ${error}`,
            },
          ],
        };
      }
    }

    case "reset_task": {
      const taskId = args?.task_id as string;
      const task = store.getTask(taskId);

      if (!task) {
        return {
          content: [{ type: "text", text: `\u274C Task ${taskId} not found` }],
        };
      }

      if (
        task.status !== TaskStatus.FAILED &&
        task.status !== TaskStatus.IN_PROGRESS
      ) {
        return {
          content: [
            {
              type: "text",
              text: `\u26A0\uFE0F Task ${taskId} is ${task.status}, not failed`,
            },
          ],
        };
      }

      task.status = TaskStatus.PENDING;
      task.error = null;
      store.updateTask(task);

      return {
        content: [
          { type: "text", text: `\uD83D\uDD04 Reset task #${task.id} to pending` },
        ],
      };
    }

    case "get_next_task": {
      const task = store.getNextPending();

      if (!task) {
        const stats = store.getStats();
        if (stats.total === 0) {
          return {
            content: [
              {
                type: "text",
                text: "\uD83D\uDCED No tasks in queue. Use add_task to add some!",
              },
            ],
          };
        } else {
          return {
            content: [
              {
                type: "text",
                text: `\u2705 All tasks complete! (${stats.completed}/${stats.total} done, ${stats.failed} failed)`,
              },
            ],
          };
        }
      }

      return {
        content: [
          {
            type: "text",
            text: `\uD83D\uDCCB Next task:

**ID**: ${task.id}
**Description**: ${task.description}
**Attempts**: ${task.attempts}/${task.maxAttempts}

Use start_task("${task.id}") to begin working on it.`,
          },
        ],
      };
    }

    case "clear_completed": {
      const removed = store.clearCompleted();
      return {
        content: [
          { type: "text", text: `\uD83E\uDDF9 Removed ${removed} completed task(s)` },
        ],
      };
    }

    default:
      throw new Error(`Unknown tool: ${name}`);
  }
});

// ============================================================================
// ENTRY POINT
// ============================================================================

async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error("Ralph Workflow MCP Server (TypeScript) running on stdio");
}

main().catch(console.error);
