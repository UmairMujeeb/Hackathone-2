from typing import List, Optional
from sqlmodel import Session, select, desc, asc
from ..models.task import Task, TaskCreate, TaskUpdate
from datetime import datetime


def get_tasks_with_filters(
    session: Session,
    user_id: str,
    status: Optional[str] = None,
    sort: Optional[str] = None
) -> List[Task]:
    """
    Retrieve tasks for a user with optional filtering and sorting

    Args:
        session: Database session
        user_id: ID of the user whose tasks to retrieve
        status: Filter by completion status ("all", "pending", "completed")
        sort: Sort by field ("created", "title", "due_date")

    Returns:
        List of Task objects matching the criteria
    """
    # Base query to filter by user_id
    query = select(Task).where(Task.user_id == user_id)

    # Apply status filter if provided
    if status and status != "all":
        if status == "pending":
            query = query.where(Task.completed == False)
        elif status == "completed":
            query = query.where(Task.completed == True)

    # Apply sorting if provided
    if sort:
        if sort == "created":
            # Sort by creation date, newest first by default
            query = query.order_by(desc(Task.created_at))
        elif sort == "title":
            # Sort by title alphabetically
            query = query.order_by(asc(Task.title))
        elif sort == "due_date":
            # Check if due_date column exists in the model
            if hasattr(Task, 'due_date') and getattr(Task, 'due_date') is not None:
                # Sort by due_date, oldest first by default
                query = query.order_by(asc(Task.due_date))
            else:
                # If due_date column doesn't exist, raise an exception
                raise ValueError("Sorting by due_date is not supported (column missing)")

    # Execute the query
    tasks = session.exec(query).all()
    return tasks


class TaskService:
    """Service class for task-related business logic"""

    def get_filtered_sorted_tasks(
        self,
        user_id: str,
        status_filter: Optional[str],
        sort_option: Optional[str],
        db_session: Session
    ) -> List[Task]:
        """
        Get tasks with optional filtering and sorting

        Args:
            user_id: ID of the user whose tasks to retrieve
            status_filter: Filter by completion status ("all", "pending", "completed")
            sort_option: Sort by field ("created", "title", "due_date")
            db_session: Database session

        Returns:
            List of Task objects matching the criteria
        """
        return get_tasks_with_filters(
            session=db_session,
            user_id=user_id,
            status=status_filter,
            sort=sort_option
        )

    def create_task(self, task_data: Task, db_session: Session) -> Task:
        """
        Create a new task

        Args:
            task_data: Task data to create
            db_session: Database session

        Returns:
            Created Task object
        """
        # Set timestamps
        task_data.created_at = datetime.utcnow()
        task_data.updated_at = datetime.utcnow()

        db_session.add(task_data)
        db_session.commit()
        db_session.refresh(task_data)

        return task_data

    def get_task_by_id_and_user(self, task_id: int, user_id: str, db_session: Session) -> Optional[Task]:
        """
        Get a specific task by ID and user ID

        Args:
            task_id: ID of the task to retrieve
            user_id: ID of the user who owns the task
            db_session: Database session

        Returns:
            Task object if found, None otherwise
        """
        task = db_session.exec(
            select(Task).where(Task.id == task_id, Task.user_id == user_id)
        ).first()

        return task

    def update_task(self, task_id: int, user_id: str, task_data: dict, db_session: Session) -> Optional[Task]:
        """
        Update a task

        Args:
            task_id: ID of the task to update
            user_id: ID of the user who owns the task
            task_data: Data to update
            db_session: Database session

        Returns:
            Updated Task object if successful, None otherwise
        """
        task = db_session.exec(
            select(Task).where(Task.id == task_id, Task.user_id == user_id)
        ).first()

        if not task:
            return None

        for key, value in task_data.items():
            setattr(task, key, value)

        task.updated_at = datetime.utcnow()

        db_session.add(task)
        db_session.commit()
        db_session.refresh(task)

        return task

    def delete_task(self, task_id: int, user_id: str, db_session: Session) -> bool:
        """
        Delete a task

        Args:
            task_id: ID of the task to delete
            user_id: ID of the user who owns the task
            db_session: Database session

        Returns:
            True if deletion was successful, False otherwise
        """
        task = db_session.exec(
            select(Task).where(Task.id == task_id, Task.user_id == user_id)
        ).first()

        if not task:
            return False

        db_session.delete(task)
        db_session.commit()

        return True