// frontend/src/lib/api.ts

// Base API URL - you might want to make this configurable
const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';

/**
 * Fetch tasks for the authenticated user with optional filters
 */
export async function fetchTasks(
  userId: string,
  status?: string,
  sort?: string,
  session?: any
): Promise<any[]> {
  // In NextAuth, we may need to get the JWT token differently
  // The token might be stored in a different property or available through a callback
  const token = session?.accessToken || session?.user?.accessToken || localStorage.getItem('auth-token');

  if (!token) {
    throw new Error("Authentication token not available. Please log in.");
  }

  const params = new URLSearchParams();
  if (status) params.append('status', status);
  if (sort) params.append('sort', sort);

  const queryString = params.toString();
  const url = `${API_BASE_URL}/api/users/${userId}/tasks${queryString ? '?' + queryString : ''}`;

  const response = await fetch(url, {
    method: 'GET',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`,
    },
  });

  if (!response.ok) {
    if (response.status === 403) {
      const errorData = await response.json().catch(() => ({ detail: "Access denied - not your tasks" }));
      throw new Error(`Access denied: ${errorData.detail || "You do not have permission to access this user's tasks"}`);
    } else if (response.status === 404) {
      throw new Error("Tasks endpoint not found on backend");
    } else {
      throw new Error(`Failed to fetch tasks: ${response.status} ${response.statusText}`);
    }
  }

  return response.json();
}

/**
 * Create a new task
 */
export async function createTask(userId: string, taskData: any, session?: any): Promise<any> {
  const token = session?.accessToken || session?.user?.accessToken || localStorage.getItem('auth-token');

  if (!token) {
    throw new Error("Authentication token not available. Please log in.");
  }

  try {
    const response = await fetch(`${API_BASE_URL}/api/users/${userId}/tasks`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`,
      },
      body: JSON.stringify(taskData),
    });

    if (!response.ok) {
      if (response.status === 403) {
        const errorData = await response.json().catch(() => ({ detail: "Access denied - not your tasks" }));
        throw new Error(`Access denied: ${errorData.detail || "You do not have permission to access this user's tasks"}`);
      } else if (response.status === 404) {
        throw new Error("Create task endpoint not found on backend");
      } else {
        const errorText = await response.text();
        throw new Error(`Failed to create task: ${response.status} ${response.statusText} - ${errorText}`);
      }
    }

    return response.json();
  } catch (error) {
    console.error("Error creating task:", error);
    throw new Error(`Failed to add task: ${(error as Error).message || "Unknown error"}`);
  }
}

/**
 * Update a task
 */
export async function updateTask(userId: string, taskId: number, taskData: any, session?: any): Promise<any> {
  const token = session?.accessToken || session?.user?.accessToken || localStorage.getItem('auth-token');

  if (!token) {
    throw new Error("Authentication token not available. Please log in.");
  }

  const response = await fetch(`${API_BASE_URL}/api/users/${userId}/tasks/${taskId}`, {
    method: 'PUT',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`,
    },
    body: JSON.stringify(taskData),
  });

  if (!response.ok) {
    if (response.status === 403) {
      const errorData = await response.json().catch(() => ({ detail: "Access denied - not your tasks" }));
      throw new Error(`Access denied: ${errorData.detail || "You do not have permission to access this user's tasks"}`);
    } else if (response.status === 404) {
      throw new Error("Update task endpoint not found on backend");
    } else {
      throw new Error(`Failed to update task: ${response.status} ${response.statusText}`);
    }
  }

  return response.json();
}

/**
 * Delete a task
 */
export async function deleteTask(userId: string, taskId: number, session?: any): Promise<void> {
  const token = session?.accessToken || session?.user?.accessToken || localStorage.getItem('auth-token');

  if (!token) {
    throw new Error("Authentication token not available. Please log in.");
  }

  const response = await fetch(`${API_BASE_URL}/api/users/${userId}/tasks/${taskId}`, {
    method: 'DELETE',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`,
    },
  });

  if (!response.ok) {
    if (response.status === 403) {
      const errorData = await response.json().catch(() => ({ detail: "Access denied - not your tasks" }));
      throw new Error(`Access denied: ${errorData.detail || "You do not have permission to access this user's tasks"}`);
    } else if (response.status === 404) {
      throw new Error("Delete task endpoint not found on backend");
    } else {
      throw new Error(`Failed to delete task: ${response.status} ${response.statusText}`);
    }
  }
}

/**
 * Toggle task completion status
 */
export async function toggleTaskCompletion(userId: string, taskId: number, completed: boolean, session?: any): Promise<any> {
  const token = session?.accessToken || session?.user?.accessToken || localStorage.getItem('auth-token');

  if (!token) {
    throw new Error("Authentication token not available. Please log in.");
  }

  const response = await fetch(`${API_BASE_URL}/api/users/${userId}/tasks/${taskId}/complete`, {
    method: 'PATCH',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`,
    },
    body: JSON.stringify({ completed }),
  });

  if (!response.ok) {
    if (response.status === 403) {
      const errorData = await response.json().catch(() => ({ detail: "Access denied - not your tasks" }));
      throw new Error(`Access denied: ${errorData.detail || "You do not have permission to access this user's tasks"}`);
    } else if (response.status === 404) {
      throw new Error("Toggle task completion endpoint not found on backend");
    } else {
      throw new Error(`Failed to update task completion: ${response.status} ${response.statusText}`);
    }
  }

  return response.json();
}