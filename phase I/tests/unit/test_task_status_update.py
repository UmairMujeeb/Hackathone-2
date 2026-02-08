import pytest
from todo_app.services.task_service import TaskService


def test_completed_status_update_functionality():
    """
    Test that completed status can be updated via the task service.
    """
    service = TaskService()
    
    # Add a new task
    task = service.add_task("Test task for status update")
    
    # Verify it starts as incomplete
    assert task.completed is False
    
    # Mark as complete
    updated_task = service.mark_task_complete(task.id)
    assert updated_task.completed is True
    
    # Mark as incomplete again
    updated_task = service.mark_task_incomplete(task.id)
    assert updated_task.completed is False


def test_completed_status_persists_through_service_operations():
    """
    Test that completed status changes persist through service operations.
    """
    service = TaskService()
    
    # Add a task
    task = service.add_task("Test task")
    assert task.completed is False
    
    # Mark as complete
    service.mark_task_complete(task.id)
    
    # Retrieve the task again and verify status
    retrieved_task = service.get_task(task.id)
    assert retrieved_task.completed is True
    
    # Mark as incomplete
    service.mark_task_incomplete(task.id)
    
    # Retrieve the task again and verify status
    retrieved_task = service.get_task(task.id)
    assert retrieved_task.completed is False