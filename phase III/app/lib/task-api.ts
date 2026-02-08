// Task API client that works with our custom auth context
// app/lib/task-api.ts

interface Task {
  id: number;
  title: string;
  description?: string;
  completed: boolean;
  user_id: string;
  created_at: string;
  updated_at: string;
}

interface CreateTaskRequest {
  title: string;
  description?: string;
  completed?: boolean;
}

interface UpdateTaskRequest {
  title?: string;
  description?: string;
  completed?: boolean;
}

interface ToggleTaskCompletionRequest {
  completed: boolean;
}

// Define query parameters for filtering and sorting
export interface TaskQueryParams {
  status?: 'all' | 'pending' | 'completed';
  sort?: 'created' | 'title' | 'created_asc' | 'title_desc';
}

class TaskApiClient {
  private baseUrl: string;

  constructor() {
    this.baseUrl = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';
  }

  private getAuthToken(): string | null {
    if (typeof window !== 'undefined') {
      return localStorage.getItem('auth_token');
    }
    return null;
  }

  private getAuthHeaders(): { [key: string]: string } {
    const token = this.getAuthToken();
    if (!token) {
      throw new Error('No valid session found');
    }

    return {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json',
    };
  }

  async get<T>(endpoint: string): Promise<T> {
    const headers = this.getAuthHeaders();
    const response = await fetch(`${this.baseUrl}${endpoint}`, {
      method: 'GET',
      headers,
    });

    if (!response.ok) {
      if (response.status === 401) {
        // Handle unauthorized - maybe redirect to login
        console.error('Unauthorized access - redirecting to login');
        window.location.href = '/';
      }
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    return response.json();
  }

  async post<T>(endpoint: string, data?: any): Promise<T> {
    const headers = this.getAuthHeaders();
    const response = await fetch(`${this.baseUrl}${endpoint}`, {
      method: 'POST',
      headers,
      body: JSON.stringify(data),
    });

    if (!response.ok) {
      if (response.status === 401) {
        // Handle unauthorized
        console.error('Unauthorized access - redirecting to login');
        window.location.href = '/';
      }
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    return response.json();
  }

  async put<T>(endpoint: string, data?: any): Promise<T> {
    const headers = this.getAuthHeaders();
    const response = await fetch(`${this.baseUrl}${endpoint}`, {
      method: 'PUT',
      headers,
      body: JSON.stringify(data),
    });

    if (!response.ok) {
      if (response.status === 401) {
        // Handle unauthorized
        console.error('Unauthorized access - redirecting to login');
        window.location.href = '/';
      }
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    return response.json();
  }

  async delete<T>(endpoint: string): Promise<T> {
    const headers = this.getAuthHeaders();
    const response = await fetch(`${this.baseUrl}${endpoint}`, {
      method: 'DELETE',
      headers,
    });

    if (!response.ok) {
      if (response.status === 401) {
        // Handle unauthorized
        console.error('Unauthorized access - redirecting to login');
        window.location.href = '/';
      }
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    return response.json();
  }

  async patch<T>(endpoint: string, data?: any): Promise<T> {
    const headers = this.getAuthHeaders();
    const response = await fetch(`${this.baseUrl}${endpoint}`, {
      method: 'PATCH',
      headers,
      body: JSON.stringify(data),
    });

    if (!response.ok) {
      if (response.status === 401) {
        // Handle unauthorized
        console.error('Unauthorized access - redirecting to login');
        window.location.href = '/';
      }
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    return response.json();
  }
}

class TaskApiService {
  private client: TaskApiClient;

  constructor() {
    this.client = new TaskApiClient();
  }

  async createTask(userId: string, taskData: CreateTaskRequest): Promise<Task> {
    return this.client.post<Task>(`/api/${userId}/tasks`, taskData);
  }

  async getTasks(userId: string, queryParams?: TaskQueryParams): Promise<Task[]> {
    // Build query string from parameters
    const queryString = new URLSearchParams();

    if (queryParams?.status && queryParams.status !== 'all') {
      queryString.append('status', queryParams.status);
    }

    if (queryParams?.sort) {
      queryString.append('sort', queryParams.sort);
    }

    const queryStr = queryString.toString();
    const endpoint = queryStr ? `/api/${userId}/tasks?${queryStr}` : `/api/${userId}/tasks`;

    return this.client.get<Task[]>(endpoint);
  }

  async getTaskById(userId: string, taskId: number): Promise<Task> {
    return this.client.get<Task>(`/api/${userId}/tasks/${taskId}`);
  }

  async updateTask(userId: string, taskId: number, taskData: UpdateTaskRequest): Promise<Task> {
    return this.client.put<Task>(`/api/${userId}/tasks/${taskId}`, taskData);
  }

  async deleteTask(userId: string, taskId: number): Promise<void> {
    await this.client.delete<void>(`/api/${userId}/tasks/${taskId}`);
  }

  async toggleTaskCompletion(userId: string, taskId: number, completed: boolean): Promise<Task> {
    return this.client.patch<Task>(`/api/${userId}/tasks/${taskId}/complete`, { completed });
  }
}

export const taskApiService = new TaskApiService();