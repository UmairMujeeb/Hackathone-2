'use client';

import { useState, useEffect } from 'react';
import { useSearchParams, useRouter, usePathname } from 'next/navigation';
import { useSession } from 'next-auth/react';
import TaskFilterControls from '@/src/components/TaskFilterControls';
import { fetchTasks as fetchTasksAPI, createTask, updateTask, deleteTask, toggleTaskCompletion } from '@/src/lib/api';

// Helper function to safely convert error objects to string
function safeStringifyError(error: unknown): string {
  if (error === null || error === undefined) {
    return String(error);
  }

  if (typeof error === 'string') {
    return error;
  }

  if (error instanceof Error) {
    return error.message || String(error);
  }

  if (typeof error === 'object') {
    try {
      // Attempt to get a meaningful string representation
      if (error && typeof (error as any).message === 'string') {
        return (error as any).message;
      }

      if (error && typeof (error as any).detail === 'string') {
        return (error as any).detail;
      }

      // Handle arrays of objects that might be causing the [object Object] issue
      if (Array.isArray(error)) {
        return error.map(item => {
          if (typeof item === 'object' && item !== null) {
            if (item.message) return String(item.message);
            if (item.detail) return String(item.detail);
            try {
              return JSON.stringify(item);
            } catch {
              return '[Array item object]';
            }
          }
          return String(item);
        }).join(', ');
      }

      // Convert to JSON string but handle circular references and limit length
      const jsonStr = JSON.stringify(error, (key, value) => {
        if (typeof value === 'object' && value !== null) {
          if (Object.keys(value).length > 10) {
            // Limit object size to avoid huge error messages
            return '[Object with many properties]';
          }
        }
        return value;
      });

      return jsonStr.length > 200 ? `${jsonStr.substring(0, 200)}...` : jsonStr;
    } catch (e) {
      // Fallback if JSON.stringify fails
      return 'An error occurred while processing the response';
    }
  }

  return String(error);
}

export default function TaskListPageContent() {
  const { data: session, status } = useSession();
  const searchParams = useSearchParams();
  const router = useRouter();
  const pathname = usePathname();
  const [tasks, setTasks] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [refreshTrigger, setRefreshTrigger] = useState(0); // To trigger re-fetch

  // State for creating new tasks
  const [newTaskTitle, setNewTaskTitle] = useState('');
  const [newTaskDescription, setNewTaskDescription] = useState('');

  // Wait for session to load, then get userId from session
  const userId = session?.user?.id;

  // Extract status and sort from search params
  const statusParam = searchParams?.get('status') || 'all'; // Default to 'all'
  const sortParam = searchParams?.get('sort') || 'created'; // Default to 'created'

  // State for filter controls
  const [statusFilter, setStatusFilter] = useState(statusParam);
  const [sortOption, setSortOption] = useState(sortParam);

  // Update state when URL params change
  useEffect(() => {
    setStatusFilter(statusParam || 'all');
    setSortOption(sortParam || 'created');
  }, [statusParam, sortParam]);

  // Function to update URL params and fetch tasks
  const updateFilters = (newStatus?: string, newSort?: string) => {
    const currentStatus = newStatus !== undefined ? newStatus : statusFilter;
    const currentSort = newSort !== undefined ? newSort : sortOption;

    // Update state
    if (newStatus !== undefined) setStatusFilter(newStatus);
    if (newSort !== undefined) setSortOption(newSort);

    // Update URL with new params
    const params = new URLSearchParams(searchParams.toString());
    if (currentStatus && currentStatus !== 'all') {
      params.set('status', currentStatus);
    } else {
      params.delete('status'); // Remove status param if it's 'all'
    }
    if (currentSort && currentSort !== 'created') {
      params.set('sort', currentSort);
    } else {
      params.delete('sort'); // Remove sort param if it's 'created'
    }

    router.push(`${pathname}?${params.toString()}`);
  };

  // Function to fetch tasks
  const fetchTasks = async () => {
    if (status === 'loading' || !session || !userId) {
      return;
    }

    try {
      setLoading(true);
      // Ensure the auth token is available in localStorage
      if (typeof window !== 'undefined' && session?.accessToken && !localStorage.getItem('auth-token')) {
        localStorage.setItem('auth-token', session.accessToken);
      }

      const fetchedTasks = await fetchTasksAPI(
        userId,
        statusFilter,
        sortOption,
        session
      );
      setTasks(fetchedTasks);
      setError(null);
    } catch (err) {
      console.error('Error fetching tasks:', err);

      // Properly handle the error to avoid [object Object] messages
      let errorMessage = 'Failed to fetch tasks';

      if (err instanceof Error) {
        errorMessage = err.message;
        
        // Check if it's the specific endpoint not found error
        if (err.message.includes("endpoint not found")) {
          errorMessage = "Failed to load tasks: endpoint not found";
        }
      } else if (err && typeof err === 'object') {
        if ('message' in err && typeof (err as any).message === 'string') {
          errorMessage = (err as any).message;
          
          // Check if it's the specific endpoint not found error
          if ((err as any).message.includes("endpoint not found")) {
            errorMessage = "Failed to load tasks: endpoint not found";
          }
        } else if ('detail' in err && typeof (err as any).detail === 'string') {
          errorMessage = (err as any).detail;
        } else {
          // Fallback to safe string conversion
          errorMessage = safeStringifyError(err);
        }
      } else if (typeof err === 'string') {
        errorMessage = err;
        
        // Check if it's the specific endpoint not found error
        if (err.includes("endpoint not found")) {
          errorMessage = "Failed to load tasks: endpoint not found";
        }
      } else {
        errorMessage = `Failed to fetch tasks: ${String(err)}`;
      }

      setError(errorMessage);
      setTasks([]);
    } finally {
      setLoading(false);
    }
  };

  // Fetch tasks when dependencies change
  useEffect(() => {
    fetchTasks();
  }, [statusFilter, sortOption, userId, session, status, refreshTrigger]);

  // Function to create a new task
  const handleCreateTask = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!newTaskTitle.trim()) {
      setError('Task title is required');
      return;
    }

    try {
      setLoading(true);
      const newTask = await createTask(userId, {
        title: newTaskTitle,
        description: newTaskDescription,
        completed: false,
      }, session);

      // Reset form
      setNewTaskTitle('');
      setNewTaskDescription('');

      // Refresh task list
      setRefreshTrigger(prev => prev + 1);
      setError(null);
    } catch (err) {
      console.error('Error creating task:', err);

      let errorMessage = 'Failed to add task';

      if (err instanceof Error) {
        errorMessage = err.message;
      } else if (err && typeof err === 'object') {
        if ('message' in err && typeof (err as any).message === 'string') {
          errorMessage = (err as any).message;
        } else if ('detail' in err && typeof (err as any).detail === 'string') {
          errorMessage = (err as any).detail;
        } else {
          errorMessage = safeStringifyError(err);
        }
      } else if (typeof err === 'string') {
        errorMessage = err;
      } else {
        errorMessage = `Failed to add task: ${String(err)}`;
      }

      setError(errorMessage);
    } finally {
      setLoading(false);
    }
  };

  // Function to update a task
  const handleUpdateTask = async (taskId: number, updatedData: { title?: string; description?: string }) => {
    try {
      setLoading(true);
      await updateTask(userId, taskId, updatedData, session);

      // Refresh task list
      setRefreshTrigger(prev => prev + 1);
      setError(null);
    } catch (err) {
      console.error('Error updating task:', err);

      let errorMessage = 'Failed to update task';

      if (err instanceof Error) {
        errorMessage = err.message;
      } else if (err && typeof err === 'object') {
        if ('message' in err && typeof (err as any).message === 'string') {
          errorMessage = (err as any).message;
        } else if ('detail' in err && typeof (err as any).detail === 'string') {
          errorMessage = (err as any).detail;
        } else {
          errorMessage = safeStringifyError(err);
        }
      } else if (typeof err === 'string') {
        errorMessage = err;
      } else {
        errorMessage = `Failed to update task: ${String(err)}`;
      }

      setError(errorMessage);
    } finally {
      setLoading(false);
    }
  };

  // Function to delete a task
  const handleDeleteTask = async (taskId: number) => {
    if (!window.confirm('Are you sure you want to delete this task?')) {
      return;
    }

    try {
      setLoading(true);
      await deleteTask(userId, taskId, session);

      // Refresh task list
      setRefreshTrigger(prev => prev + 1);
      setError(null);
    } catch (err) {
      console.error('Error deleting task:', err);

      let errorMessage = 'Failed to delete task';

      if (err instanceof Error) {
        errorMessage = err.message;
      } else if (err && typeof err === 'object') {
        if ('message' in err && typeof (err as any).message === 'string') {
          errorMessage = (err as any).message;
        } else if ('detail' in err && typeof (err as any).detail === 'string') {
          errorMessage = (err as any).detail;
        } else {
          errorMessage = safeStringifyError(err);
        }
      } else if (typeof err === 'string') {
        errorMessage = err;
      } else {
        errorMessage = `Failed to delete task: ${String(err)}`;
      }

      setError(errorMessage);
    } finally {
      setLoading(false);
    }
  };

  // Function to toggle task completion status
  const handleToggleTaskStatus = async (taskId: number, currentStatus: boolean) => {
    try {
      setLoading(true);
      await toggleTaskCompletion(userId, taskId, !currentStatus, session);

      // Refresh task list
      setRefreshTrigger(prev => prev + 1);
      setError(null);
    } catch (err) {
      console.error('Error toggling task status:', err);

      let errorMessage = 'Failed to update task status';

      if (err instanceof Error) {
        errorMessage = err.message;
      } else if (err && typeof err === 'object') {
        if ('message' in err && typeof (err as any).message === 'string') {
          errorMessage = (err as any).message;
        } else if ('detail' in err && typeof (err as any).detail === 'string') {
          errorMessage = (err as any).detail;
        } else {
          errorMessage = safeStringifyError(err);
        }
      } else if (typeof err === 'string') {
        errorMessage = err;
      } else {
        errorMessage = `Failed to update task status: ${String(err)}`;
      }

      setError(errorMessage);
    } finally {
      setLoading(false);
    }
  };

  if (status === 'loading' || loading) {
    return (
      <div className="container mx-auto py-10">
        <h1 className="text-3xl font-bold mb-6">My Tasks</h1>
        <div className="flex justify-center items-center">
          <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
        </div>
      </div>
    );
  }

  if (!session) {
    return (
      <div className="container mx-auto py-10">
        <h1 className="text-3xl font-bold mb-6">My Tasks</h1>
        <div className="bg-yellow-100 border border-yellow-400 text-yellow-700 px-4 py-3 rounded relative" role="alert">
          <strong className="font-bold">Authentication Required: </strong>
          <span className="block sm:inline">Please log in to view your tasks.</span>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container mx-auto py-10">
        <h1 className="text-3xl font-bold mb-6">My Tasks</h1>
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded relative" role="alert">
          <strong className="font-bold">Error: </strong>
          <span className="block sm:inline">{error}</span>
        </div>
      </div>
    );
  }

  return (
    <div className="container mx-auto py-10">
      <h1 className="text-3xl font-bold mb-6">My Tasks</h1>

      {/* Create Task Form */}
      <div className="mb-8 p-6 bg-white rounded-lg shadow-md">
        <h2 className="text-xl font-semibold mb-4">Add New Task</h2>
        <form onSubmit={handleCreateTask}>
          <div className="mb-4">
            <input
              type="text"
              value={newTaskTitle}
              onChange={(e) => setNewTaskTitle(e.target.value)}
              placeholder="Task title"
              className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              required
            />
          </div>
          <div className="mb-4">
            <textarea
              value={newTaskDescription}
              onChange={(e) => setNewTaskDescription(e.target.value)}
              placeholder="Task description"
              className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              rows={3}
            />
          </div>
          <button
            type="submit"
            disabled={loading}
            className="bg-green-600 hover:bg-green-700 text-white font-medium py-2 px-4 rounded-md transition duration-200 disabled:opacity-50"
          >
            {loading ? 'Adding...' : 'Add Task'}
          </button>
        </form>
      </div>

      <TaskFilterControls
        statusFilter={statusFilter}
        sortOption={sortOption}
        onStatusChange={(status) => updateFilters(status, undefined)}
        onSortChange={(sort) => updateFilters(undefined, sort)}
      />

      <div className="bg-white shadow overflow-hidden sm:rounded-md">
        <ul className="divide-y divide-gray-200">
          {tasks.length === 0 ? (
            <li className="px-6 py-12 text-center">
              <p className="text-gray-500">No tasks found</p>
            </li>
          ) : (
            tasks.map((task) => (
              <li key={task.id} className="hover:bg-gray-50 transition-colors">
                <div className="px-6 py-4">
                  <div className="flex items-center justify-between">
                    <div className="text-sm font-medium text-gray-900 truncate">
                      {task.title}
                    </div>
                    <div className="ml-2 flex-shrink-0 flex space-x-2">
                      <button
                        onClick={() => handleToggleTaskStatus(task.id, task.completed)}
                        className={`px-3 py-1 rounded text-xs font-medium ${
                          task.completed
                            ? 'bg-yellow-100 text-yellow-800 hover:bg-yellow-200'
                            : 'bg-green-100 text-green-800 hover:bg-green-200'
                        }`}
                      >
                        {task.completed ? 'Mark Incomplete' : 'Mark Complete'}
                      </button>
                      <button
                        onClick={() => {
                          const newTitle = prompt('Edit task title:', task.title);
                          if (newTitle !== null && newTitle.trim() !== '') {
                            handleUpdateTask(task.id, { title: newTitle.trim() });
                          }
                        }}
                        className="px-3 py-1 bg-blue-100 text-blue-800 rounded text-xs font-medium hover:bg-blue-200"
                      >
                        Edit
                      </button>
                      <button
                        onClick={() => handleDeleteTask(task.id)}
                        className="px-3 py-1 bg-red-100 text-red-800 rounded text-xs font-medium hover:bg-red-200"
                      >
                        Delete
                      </button>
                    </div>
                  </div>
                  {task.description && (
                    <div className="mt-1 text-sm text-gray-500">
                      {task.description}
                    </div>
                  )}
                  <div className="mt-2 flex items-center justify-between">
                    <div className="text-xs text-gray-400">
                      Created: {new Date(task.created_at).toLocaleDateString()}
                    </div>
                    <div className="flex items-center">
                      <span className={`inline-flex px-2 py-1 text-xs font-semibold rounded-full ${
                        task.completed
                          ? 'bg-green-100 text-green-800'
                          : 'bg-yellow-100 text-yellow-800'
                      }`}>
                        {task.completed ? 'Completed' : 'Pending'}
                      </span>
                    </div>
                  </div>
                </div>
              </li>
            ))
          )}
        </ul>
      </div>
    </div>
  );
}