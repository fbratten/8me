/**
 * Ralph Workflow MCP Server - Task Store
 *
 * JSON-based task storage with file persistence.
 */

import * as fs from "fs";
import * as path from "path";
import { Task, TaskData, TaskStats, TaskStatus } from "./types.js";

export class TaskStore {
  private filepath: string;

  constructor(filepath: string = "ralph-tasks.json") {
    this.filepath = path.resolve(filepath);
    this.ensureFile();
  }

  private ensureFile(): void {
    let needsInit = false;

    if (!fs.existsSync(this.filepath)) {
      needsInit = true;
    } else {
      try {
        const content = fs.readFileSync(this.filepath, "utf-8").trim();
        if (!content) {
          needsInit = true;
        }
      } catch {
        needsInit = true;
      }
    }

    if (needsInit) {
      this.save({
        tasks: [],
        metadata: {
          created: new Date().toISOString(),
          lastUpdated: new Date().toISOString(),
        },
      });
    }
  }

  private load(): TaskData {
    const content = fs.readFileSync(this.filepath, "utf-8");
    return JSON.parse(content) as TaskData;
  }

  private save(data: TaskData): void {
    // Ensure metadata exists (handles malformed JSON files)
    if (!data.metadata) {
      data.metadata = {
        created: new Date().toISOString(),
        lastUpdated: new Date().toISOString(),
      };
    }
    data.metadata.lastUpdated = new Date().toISOString();
    fs.writeFileSync(this.filepath, JSON.stringify(data, null, 2));
  }

  getAllTasks(): Task[] {
    const data = this.load();
    return data.tasks;
  }

  getTask(taskId: string): Task | null {
    const tasks = this.getAllTasks();
    return tasks.find((t) => t.id === taskId) || null;
  }

  addTask(description: string, taskId?: string): Task {
    const data = this.load();

    // Generate ID if not provided
    if (!taskId) {
      const existingIds = data.tasks
        .map((t) => parseInt(t.id, 10))
        .filter((id) => !isNaN(id));
      const maxId = existingIds.length > 0 ? Math.max(...existingIds) : 0;
      taskId = String(maxId + 1);
    }

    const now = new Date().toISOString();
    const task: Task = {
      id: taskId,
      description,
      status: TaskStatus.PENDING,
      attempts: 0,
      maxAttempts: 3,
      result: null,
      error: null,
      createdAt: now,
      updatedAt: now,
      completedAt: null,
    };

    data.tasks.push(task);
    this.save(data);
    return task;
  }

  updateTask(task: Task): void {
    task.updatedAt = new Date().toISOString();
    const data = this.load();
    const index = data.tasks.findIndex((t) => t.id === task.id);
    if (index !== -1) {
      data.tasks[index] = task;
      this.save(data);
    }
  }

  getNextPending(): Task | null {
    const tasks = this.getAllTasks();
    return tasks.find((t) => t.status === TaskStatus.PENDING) || null;
  }

  getCurrent(): Task | null {
    const tasks = this.getAllTasks();
    return tasks.find((t) => t.status === TaskStatus.IN_PROGRESS) || null;
  }

  getStats(): TaskStats {
    const tasks = this.getAllTasks();
    const stats: TaskStats = {
      total: tasks.length,
      pending: 0,
      inProgress: 0,
      completed: 0,
      failed: 0,
    };

    for (const task of tasks) {
      switch (task.status) {
        case TaskStatus.PENDING:
          stats.pending++;
          break;
        case TaskStatus.IN_PROGRESS:
          stats.inProgress++;
          break;
        case TaskStatus.COMPLETED:
          stats.completed++;
          break;
        case TaskStatus.FAILED:
          stats.failed++;
          break;
      }
    }

    return stats;
  }

  clearCompleted(): number {
    const data = this.load();
    const originalCount = data.tasks.length;
    data.tasks = data.tasks.filter((t) => t.status !== TaskStatus.COMPLETED);
    this.save(data);
    return originalCount - data.tasks.length;
  }
}
