"""
Main entry point for the Todo application with both CLI and API interfaces.
"""
from fastapi import FastAPI, HTTPException, Query
from typing import List, Optional
from todo_app.services.task_service import TaskService
from todo_app.cli.interface import CLIInterface


# Initialize the task service as a global instance
task_service = TaskService()

# Create FastAPI app
app = FastAPI(title="Todo App API", description="API for managing todo tasks with enhanced features")


# API Models (using the same structure as the Task model but for API)
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional


class TaskRequest(BaseModel):
    title: str
    description: Optional[str] = ""
    priority: Optional[str] = "medium"
    tags: Optional[List[str]] = []
    completed: Optional[bool] = False


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    completed: bool
    created_at: str
    priority: str
    tags: List[str]
    due_date: Optional[str] = None


def task_to_response(task) -> TaskResponse:
    """Convert a Task object to TaskResponse model."""
    return TaskResponse(
        id=task.id,
        title=task.title,
        description=task.description,
        completed=task.completed,
        created_at=task.created_at.isoformat(),
        priority=task.priority,
        tags=task.tags,
        due_date=task.due_date.isoformat() if task.due_date else None
    )


@app.post("/tasks", response_model=TaskResponse, status_code=201)
def create_task(task_request: TaskRequest):
    """
    Create a new task with validation.
    Implements: task-api.yaml
    """
    try:
        task = task_service.add_task(
            title=task_request.title,
            description=task_request.description,
            priority=task_request.priority,
            tags=task_request.tags
        )
        return task_to_response(task)
    except ValueError as e:
        raise HTTPException(status_code=400, detail={"error": str(e), "code": "INVALID_PRIORITY"})


@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int):
    """
    Get a task by its ID.
    Implements: task-api.yaml
    """
    task = task_service.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task_to_response(task)


@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_request: TaskRequest):
    """
    Update a task's properties.
    Implements: task-api.yaml
    """
    task = task_service.update_task(
        task_id=task_id,
        title=task_request.title,
        description=task_request.description,
        priority=task_request.priority,
        tags=task_request.tags,
        completed=task_request.completed
    )
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task_to_response(task)


@app.patch("/tasks/{task_id}/complete", response_model=TaskResponse)
def mark_task_complete(task_id: int):
    """
    Mark a task as complete.
    Implements: task-api.yaml
    """
    task = task_service.mark_task_complete(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task_to_response(task)


@app.patch("/tasks/{task_id}/incomplete", response_model=TaskResponse)
def mark_task_incomplete(task_id: int):
    """
    Mark a task as incomplete.
    Implements: task-api.yaml
    """
    task = task_service.mark_task_incomplete(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task_to_response(task)


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    """
    Delete a task by its ID.
    Implements: task-api.yaml
    """
    success = task_service.delete_task(task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": f"Task {task_id} deleted successfully"}


@app.get("/tasks", response_model=List[TaskResponse])
def list_tasks(
    sort: str = Query("created_at", description="Field to sort by"),
    order: str = Query("desc", description="Sort direction (asc/desc)"),
    priority: Optional[str] = Query(None, description="Filter by priority"),
    status: Optional[str] = Query(None, description="Filter by completion status"),
    tag: Optional[str] = Query(None, description="Filter by tag")
):
    """
    List tasks with optional sorting and filtering.
    Implements: task-api.yaml
    """
    # Apply filters using the service's filter method
    all_tasks = task_service.list_tasks()

    # Apply filters similar to the filter_tasks method
    if priority is not None or status is not None or tag is not None:
        # Apply filters similar to filter_tasks method
        if status is not None:
            if status == "complete":
                all_tasks = [task for task in all_tasks if task.completed]
            elif status == "incomplete":
                all_tasks = [task for task in all_tasks if not task.completed]

        if priority is not None:
            if priority in ["high", "medium", "low"]:
                all_tasks = [task for task in all_tasks if task.priority == priority]

        if tag is not None:
            # Filter by single tag
            all_tasks = [task for task in all_tasks if tag.lower() in [t.lower() for t in task.tags]]
    else:
        # If no filters, get all tasks
        all_tasks = task_service.list_tasks()

    # Sort the tasks using the service's sort method
    # We'll implement the sorting logic directly here to match the API requirements
    priority_order = {"high": 3, "medium": 2, "low": 1}

    if sort == "priority":
        # Sort by priority with creation date as secondary sort (for stability)
        # Secondary sort (creation date) is always ascending to maintain stability
        if order == "desc":
            # Sort priority descending, creation date ascending (for stability)
            all_tasks = sorted(all_tasks, key=lambda t: t.created_at)  # First by date (asc)
            all_tasks = sorted(all_tasks, key=lambda t: priority_order[t.priority], reverse=True)  # Then by priority (desc), stable
        else:
            # Sort priority ascending, creation date ascending (for stability)
            all_tasks = sorted(all_tasks, key=lambda t: t.created_at)  # First by date (asc)
            all_tasks = sorted(all_tasks, key=lambda t: priority_order[t.priority])  # Then by priority (asc), stable
    elif sort == "title":
        # Sort by title with creation date as secondary sort (for stability)
        # Secondary sort (creation date) is always ascending to maintain stability
        if order == "desc":
            # Sort title descending, creation date ascending (for stability)
            all_tasks = sorted(all_tasks, key=lambda t: t.created_at)  # First by date (asc)
            all_tasks = sorted(all_tasks, key=lambda t: t.title.lower(), reverse=True)  # Then by title (desc), stable
        else:
            # Sort title ascending, creation date ascending (for stability)
            all_tasks = sorted(all_tasks, key=lambda t: t.created_at)  # First by date (asc)
            all_tasks = sorted(all_tasks, key=lambda t: t.title.lower())  # Then by title (asc), stable
    elif sort == "created_at":
        # Sort by creation date only
        all_tasks = sorted(all_tasks,
                         key=lambda t: t.created_at,
                         reverse=(order == "desc"))
    else:
        # Default sort by creation date
        all_tasks = sorted(all_tasks, key=lambda t: t.created_at, reverse=(order == "desc"))

    return [task_to_response(task) for task in all_tasks]


@app.get("/tasks/search")
def search_tasks(
    q: str = Query(..., description="Search query string"),
    priority: Optional[str] = Query(None, description="Filter by priority"),
    status: Optional[str] = Query(None, description="Filter by completion status"),
    tag: Optional[str] = Query(None, description="Filter by tag")
):
    """
    Search tasks by keyword with optional filtering.
    Implements: task-api.yaml
    """
    # Perform search
    results = task_service.search_tasks(q)

    # Apply additional filters
    if priority and priority in ["high", "medium", "low"]:
        results = [task for task in results if task.priority == priority]

    if status:
        if status == "complete":
            results = [task for task in results if task.completed]
        elif status == "incomplete":
            results = [task for task in results if not task.completed]

    if tag:
        results = [task for task in results if tag.lower() in [t.lower() for t in task.tags]]

    # Format response
    response = {
        "results": [task_to_response(task) for task in results],
        "total": len(results)
    }

    # Add message if no results found
    if len(results) == 0:
        response["message"] = "No tasks found matching your criteria"

    return response


def main():
    """
    Main entry point for the CLI interface.
    """
    # Initialize the CLI interface with the shared task service
    cli_interface = CLIInterface(task_service)

    # Run the CLI interface
    cli_interface.run()


if __name__ == "__main__":
    main()