import time
from fastapi import APIRouter, HTTPException, status, Depends, Query
from pydantic import BaseModel
from typing import List, Optional
from src.dependencies.auth import get_current_user
from src.models.task import Task, TaskRead, TaskUpdate, TaskCreate
from src.services.task_service import TaskService
from sqlmodel import Session
from src.db.database import engine


router = APIRouter()
task_service = TaskService()


class TaskCompletionUpdate(BaseModel):
    completed: bool




def validate_status_param(status: Optional[str] = Query(None)) -> Optional[str]:
    """Validate the status query parameter"""
    if status is None:
        return None
    if status not in ["all", "pending", "completed"]:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Invalid status value: '{status}'. Valid values are: 'all', 'pending', 'completed'"
        )
    return status


def validate_sort_param(sort: Optional[str] = Query(None)) -> Optional[str]:
    """Validate the sort query parameter"""
    if sort is None:
        return None
    if sort not in ["created", "title", "due_date"]:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Invalid sort value: '{sort}'. Valid values are: 'created', 'title', 'due_date'"
        )
    return sort




@router.get("/{user_id}/tasks", response_model=List[TaskRead])
async def get_tasks_list(
    user_id: str,
    status_param: Optional[str] = Depends(validate_status_param),
    sort_param: Optional[str] = Depends(validate_sort_param),
    current_user: dict = Depends(get_current_user)
):
    # Log the query parameters for debugging
    print("Tasks endpoint called for user_id:", user_id)
    print(f"Tasks list request - user: {user_id}, status: {status_param}, sort: {sort_param}")

    # Verify that the user_id in the path matches the authenticated user
    print(f"Token user_id: {current_user['user_id']}, Path user_id: {user_id}")
    if current_user["user_id"] != user_id:
        print(f"User ID mismatch: token user_id={current_user['user_id']} does not match path user_id={user_id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view tasks for another user"
        )

    """
    Get all tasks for the authenticated user with optional filtering and sorting.
    Verifies that the user_id in the path matches the authenticated user.
    """

    # Performance monitoring: record start time
    start_time = time.time()

    # Get tasks for the user from the database with optional filtering and sorting
    with Session(engine) as session:
        try:
            tasks = task_service.get_filtered_sorted_tasks(
                user_id=current_user["user_id"],
                status_filter=status_param,
                sort_option=sort_param,
                db_session=session
            )
            # Log performance metrics
            elapsed_time = time.time() - start_time
            print(f"[PERFORMANCE] GET /api/users/{user_id}/tasks took {elapsed_time:.3f}s with params: status={status_param}, sort={sort_param}, result_count={len(tasks)}")

            return tasks
        except ValueError as ve:
            # Handle ValueError for unsupported sort options like due_date
            elapsed_time = time.time() - start_time
            print(f"[PERFORMANCE] GET /api/users/{user_id}/tasks failed after {elapsed_time:.3f}s with params: status={status_param}, sort={sort_param}. Error: {str(ve)}")
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=str(ve)
            )
        except HTTPException:
            # Re-raise HTTP exceptions from the service layer
            elapsed_time = time.time() - start_time
            print(f"[PERFORMANCE] GET /api/users/{user_id}/tasks failed after {elapsed_time:.3f}s with params: status={status_param}, sort={sort_param}")
            raise
        except Exception as e:
            # Handle any unexpected errors
            elapsed_time = time.time() - start_time
            print(f"[PERFORMANCE] GET /api/users/{user_id}/tasks failed with unexpected error after {elapsed_time:.3f}s: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="An unexpected error occurred while retrieving tasks"
            )


@router.post("/{user_id}/tasks", response_model=TaskRead)
async def create_task(
    user_id: str,
    task: TaskCreate,
    current_user: dict = Depends(get_current_user)
):
    """
    Create a new task for the authenticated user.
    Verifies that the user_id in the path matches the authenticated user.
    """
    # Verify that the user_id in the path matches the authenticated user
    print("Creating task for user:", user_id, "title:", task.title)
    print(f"Token user_id: {current_user['user_id']}, Path user_id: {user_id}")
    if current_user["user_id"] != user_id:
        print(f"User ID mismatch: token user_id={current_user['user_id']} does not match path user_id={user_id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to create tasks for another user"
        )

    # Create a new task in the database
    with Session(engine) as session:
        # Create task with the authenticated user's ID
        task_obj = Task(
            title=task.title,
            description=task.description,
            completed=task.completed,
            user_id=current_user["user_id"],  # Use the authenticated user's ID, not from the request body
            due_date=task.due_date
        )

        created_task = task_service.create_task(
            task_data=task_obj,
            db_session=session
        )
        print("Task created:", created_task.id, "title:", created_task.title, "user:", user_id)
        return created_task


@router.get("/{user_id}/tasks/{task_id}", response_model=TaskRead)
async def get_task(
    user_id: str,
    task_id: int,
    current_user: dict = Depends(get_current_user)
):
    """
    Get a specific task for the authenticated user.
    Verifies that the user_id in the path matches the authenticated user.
    """
    # Verify that the user_id in the path matches the authenticated user
    print(f"Token user_id: {current_user['user_id']}, Path user_id: {user_id}")
    if current_user["user_id"] != user_id:
        print(f"User ID mismatch: token user_id={current_user['user_id']} does not match path user_id={user_id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view tasks for another user"
        )

    # Get the specific task from the database
    with Session(engine) as session:
        task = task_service.get_task_by_id_and_user(
            task_id=task_id,
            user_id=current_user["user_id"],
            db_session=session
        )
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        return task


@router.put("/{user_id}/tasks/{task_id}", response_model=TaskRead)
async def update_task(
    user_id: str,
    task_id: int,
    task_update: TaskUpdate,
    current_user: dict = Depends(get_current_user)
):
    """
    Update a specific task for the authenticated user.
    Verifies that the user_id in the path matches the authenticated user.
    """
    # Verify that the user_id in the path matches the authenticated user
    if current_user["user_id"] != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update tasks for another user"
        )

    # Update the task in the database
    with Session(engine) as session:
        updated_task = task_service.update_task(
            task_id=task_id,
            user_id=current_user["user_id"],
            task_data=task_update.dict(exclude_unset=True),
            db_session=session
        )
        if not updated_task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        return updated_task


@router.delete("/{user_id}/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    user_id: str,
    task_id: int,
    current_user: dict = Depends(get_current_user)
):
    """
    Delete a specific task for the authenticated user.
    Verifies that the user_id in the path matches the authenticated user.
    """
    # Verify that the user_id in the path matches the authenticated user
    if current_user["user_id"] != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete tasks for another user"
        )

    # Delete the task from the database
    with Session(engine) as session:
        success = task_service.delete_task(
            task_id=task_id,
            user_id=current_user["user_id"],
            db_session=session
        )
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        return


@router.patch("/{user_id}/tasks/{task_id}/complete", response_model=TaskRead)
async def toggle_task_completion(
    user_id: str,
    task_id: int,
    task_update: TaskCompletionUpdate,
    current_user: dict = Depends(get_current_user)
):
    """
    Toggle the completion status of a specific task for the authenticated user.
    Verifies that the user_id in the path matches the authenticated user.
    """
    # Verify that the user_id in the path matches the authenticated user
    if current_user["user_id"] != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to toggle tasks for another user"
        )

    # Update the task's completion status in the database
    with Session(engine) as session:
        updated_task = task_service.update_task(
            task_id=task_id,
            user_id=current_user["user_id"],
            task_data={"completed": task_update.completed},
            db_session=session
        )
        if not updated_task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        return updated_task


