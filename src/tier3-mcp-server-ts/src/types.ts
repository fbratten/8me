/**
 * Ralph Workflow MCP Server - Types
 *
 * Type definitions for the task management system.
 */

export enum TaskStatus {
  PENDING = "pending",
  IN_PROGRESS = "in_progress",
  COMPLETED = "completed",
  FAILED = "failed",
}

export interface Task {
  id: string;
  description: string;
  status: TaskStatus;
  attempts: number;
  maxAttempts: number;
  result: string | null;
  error: string | null;
  createdAt: string;
  updatedAt: string;
  completedAt: string | null;
}

export interface TaskData {
  tasks: Task[];
  metadata?: {
    created: string;
    lastUpdated: string;
  };
}

export interface TaskStats {
  total: number;
  pending: number;
  inProgress: number;
  completed: number;
  failed: number;
}
