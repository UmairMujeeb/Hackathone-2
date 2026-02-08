# Quickstart Guide: Task Filtering and Sorting

## Overview
This guide explains how to implement and use the task filtering and sorting functionality in the Hackathon Phase 2 Todo Full-Stack Web Application.

## Backend Implementation

### 1. Update Task Service
Create or enhance the task service to handle filtering and sorting:

```python
# backend/src/services/task_service.py
from sqlmodel import select, Session
from backend.src.models.task import Task
from typing import Optional

def get_filtered_sorted_tasks(
    session: Session,
    user_id: str,
    status: Optional[str] = None,
    sort: Optional[str] = None
):
    query = select(Task).where(Task.user_id == user_id)
    
    # Apply status filter
    if status == "pending":
        query = query.where(Task.completed == False)
    elif status == "completed":
        query = query.where(Task.completed == True)
    # "all" is default, no filter needed
    
    # Apply sorting
    if sort == "title":
        query = query.order_by(Task.title.asc())
    elif sort == "created":
        query = query.order_by(Task.created_at.desc())
    elif sort == "due_date":
        # Check if due_date column exists
        if hasattr(Task, 'due_date'):
            query = query.order_by(Task.due_date.desc())
        else:
            raise ValueError("due_date sorting not supported (column missing)")
    else:
        # Default sort by created date descending
        query = query.order_by(Task.created_at.desc())
    
    return session.exec(query).all()
```

### 2. Update API Endpoint
Enhance the existing task endpoint to accept query parameters:

```python
# backend/src/api/tasks.py
from fastapi import APIRouter, Depends, Query
from sqlmodel import Session
from backend.src.dependencies.auth import get_current_user
from backend.src.database import get_session
from backend.src.services.task_service import get_filtered_sorted_tasks

router = APIRouter()

@router.get("/{user_id}/tasks")
async def get_tasks(
    user_id: str,
    session: Session = Depends(get_session),
    current_user = Depends(get_current_user),
    status: str = Query(None, regex="^(all|pending|completed)$"),
    sort: str = Query(None, regex="^(created|title|due_date)$")
):
    # Verify user_id matches authenticated user
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Set defaults if not provided
    if not status:
        status = "all"
    if not sort:
        sort = "created"
    
    try:
        tasks = get_filtered_sorted_tasks(session, user_id, status, sort)
        return tasks
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
```

## Frontend Implementation

### 1. Update API Client
Modify the API client to support query parameters:

```typescript
// frontend/src/lib/api.ts
export const getTasks = async (
  userId: string, 
  status?: 'all' | 'pending' | 'completed',
  sort?: 'created' | 'title' | 'due_date'
) => {
  let url = `/api/${userId}/tasks`;
  
  const params = new URLSearchParams();
  if (status && status !== 'all') params.append('status', status);
  if (sort && sort !== 'created') params.append('sort', sort);
  
  if (params.toString()) {
    url += '?' + params.toString();
  }
  
  const response = await fetch(url, {
    headers: {
      'Authorization': `Bearer ${getToken()}`
    }
  });
  
  if (!response.ok) {
    throw new Error(`Failed to fetch tasks: ${response.statusText}`);
  }
  
  return response.json();
};
```

### 2. Create Filter Controls Component
Create a component for the filter and sort controls:

```tsx
// frontend/src/components/TaskFilterControls.tsx
import { useState, useEffect } from 'react';
import { useSearchParams } from 'next/navigation';

const TaskFilterControls = ({ onFiltersChange }) => {
  const [searchParams, setSearchParams] = useSearchParams();
  const [status, setStatus] = useState(searchParams.get('status') || 'all');
  const [sort, setSort] = useState(searchParams.get('sort') || 'created');

  useEffect(() => {
    const params = new URLSearchParams(searchParams);
    if (status !== 'all') {
      params.set('status', status);
    } else {
      params.delete('status');
    }
    
    if (sort !== 'created') {
      params.set('sort', sort);
    } else {
      params.delete('sort');
    }
    
    // Notify parent component of filter changes
    onFiltersChange({ status, sort });
  }, [status, sort]);

  return (
    <div className="flex space-x-4 mb-4">
      <div>
        <label htmlFor="status-filter" className="block text-sm font-medium text-gray-700">
          Status
        </label>
        <select
          id="status-filter"
          value={status}
          onChange={(e) => setStatus(e.target.value)}
          className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 sm:text-sm"
        >
          <option value="all">All</option>
          <option value="pending">Pending</option>
          <option value="completed">Completed</option>
        </select>
      </div>
      
      <div>
        <label htmlFor="sort-order" className="block text-sm font-medium text-gray-700">
          Sort By
        </label>
        <select
          id="sort-order"
          value={sort}
          onChange={(e) => setSort(e.target.value)}
          className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 sm:text-sm"
        >
          <option value="created">Newest first</option>
          <option value="created-asc">Oldest first</option>
          <option value="title">Title A-Z</option>
          <option value="title-desc">Title Z-A</option>
          <option value="due_date">Due date</option>
        </select>
      </div>
    </div>
  );
};

export default TaskFilterControls;
```

### 3. Integrate into Task List Page
Integrate the controls into the main task list page:

```tsx
// frontend/app/tasks/page.tsx
'use client';

import { useState, useEffect } from 'react';
import { getTasks } from '@/lib/api';
import TaskFilterControls from '@/components/TaskFilterControls';
import TaskList from '@/components/TaskList';

const TasksPage = () => {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filters, setFilters] = useState({
    status: 'all',
    sort: 'created'
  });

  const fetchTasks = async () => {
    setLoading(true);
    try {
      const data = await getTasks('current_user_id', filters.status, filters.sort);
      setTasks(data);
    } catch (error) {
      console.error('Failed to fetch tasks:', error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchTasks();
  }, [filters]);

  const handleFiltersChange = (newFilters) => {
    setFilters(newFilters);
  };

  return (
    <div className="container mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold mb-6">My Tasks</h1>
      
      <TaskFilterControls onFiltersChange={handleFiltersChange} />
      
      {loading ? (
        <p>Loading tasks...</p>
      ) : (
        <TaskList tasks={tasks} />
      )}
    </div>
  );
};

export default TasksPage;
```

## Testing

### Backend Tests
```bash
# Run backend tests
cd backend
pytest tests/unit/test_task_filter_sort.py
pytest tests/integration/test_task_filter_sort.py
```

### Frontend Tests
```bash
# Run frontend tests
cd frontend
npm test TaskFilterControls.test.tsx
npm test TaskList.test.tsx
```

## API Contract

### Request
```
GET /api/{user_id}/tasks?status={status}&sort={sort}
Authorization: Bearer {jwt_token}
```

### Parameters
- **status** (optional): "all", "pending", "completed" (default: "all")
- **sort** (optional): "created", "title", "due_date" (default: "created")

### Response
```json
[
  {
    "id": 1,
    "title": "Sample task",
    "description": "Task description",
    "completed": false,
    "user_id": "user123",
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-01T00:00:00Z"
  }
]
```

### Error Responses
- **401 Unauthorized**: Invalid or missing JWT token
- **403 Forbidden**: User trying to access another user's tasks
- **422 Unprocessable Entity**: Invalid query parameter values