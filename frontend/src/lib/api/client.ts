import { authService } from '../auth';

export interface Task {
  id: string;
  title: string;
  description?: string;
  completed: boolean;
  user_id: string;
  created_at: string;
  updated_at: string;
}

export interface CreateTaskData {
  title: string;
  description?: string;
}

export interface UpdateTaskData {
  title?: string;
  description?: string;
  completed?: boolean;
}

class ApiClient {
  private baseUrl: string;

  constructor() {
    this.baseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000/api';
  }

  // Get all tasks for the authenticated user
  async getTasks(): Promise<Task[]> {
    const headers = authService.getAuthHeaders();

    const response = await fetch(`${this.baseUrl}/tasks`, {
      headers,
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      const errorMessage = errorData.error || `Failed to fetch tasks: ${response.status} ${response.statusText}`;
      throw new Error(errorMessage);
    }

    return response.json();
  }

  // Create a new task
  async createTask(taskData: CreateTaskData): Promise<Task> {
    const headers = authService.getAuthHeaders();

    const response = await fetch(`${this.baseUrl}/tasks`, {
      method: 'POST',
      headers,
      body: JSON.stringify(taskData),
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      const errorMessage = errorData.error || `Failed to create task: ${response.status} ${response.statusText}`;
      throw new Error(errorMessage);
    }

    return response.json();
  }

  // Update an existing task
  async updateTask(taskId: string, taskData: UpdateTaskData): Promise<Task> {
    const headers = authService.getAuthHeaders();

    const response = await fetch(`${this.baseUrl}/tasks/${taskId}`, {
      method: 'PUT',
      headers,
      body: JSON.stringify(taskData),
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      const errorMessage = errorData.error || `Failed to update task: ${response.status} ${response.statusText}`;
      throw new Error(errorMessage);
    }

    return response.json();
  }

  // Toggle task completion status
  async toggleTask(taskId: string): Promise<Task> {
    const headers = authService.getAuthHeaders();

    const response = await fetch(`${this.baseUrl}/tasks/${taskId}/toggle`, {
      method: 'PATCH',
      headers,
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      const errorMessage = errorData.error || `Failed to toggle task: ${response.status} ${response.statusText}`;
      throw new Error(errorMessage);
    }

    return response.json();
  }

  // Delete a task
  async deleteTask(taskId: string): Promise<void> {
    const headers = authService.getAuthHeaders();

    const response = await fetch(`${this.baseUrl}/tasks/${taskId}`, {
      method: 'DELETE',
      headers,
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      const errorMessage = errorData.error || `Failed to delete task: ${response.status} ${response.statusText}`;
      throw new Error(errorMessage);
    }
  }
}

export const apiClient = new ApiClient();