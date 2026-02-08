import pytest
from todo_app.services.task_service import TaskService


def test_task_creation_endpoint_integration():
    """
    Integration test for task creation functionality.
    """
    service = TaskService()
    
    # Create a task via the service (simulating endpoint)
    title = "Integration test task"
    description = "This is a test for task creation"
    task = service.add_task(title, description)
    
    # Verify the task was created with all required properties
    assert task.title == title
    assert task.description == description
    assert task.completed is False  # Default status
    assert task.id is not None  # Auto-generated ID
    assert task.created_at is not None  # Auto-generated timestamp
    
    # Verify the task can be retrieved from the service
    retrieved_task = service.get_task(task.id)
    assert retrieved_task is not None
    assert retrieved_task.title == task.title
    assert retrieved_task.description == task.description
    assert retrieved_task.completed == task.completed
    assert retrieved_task.id == task.id
    assert retrieved_task.created_at == task.created_at


def test_multiple_task_creation_with_unique_ids():
    """
    Integration test to ensure multiple tasks have unique IDs.
    """
    service = TaskService()
    
    # Create multiple tasks
    task1 = service.add_task("First task", "Description for first task")
    task2 = service.add_task("Second task", "Description for second task")
    task3 = service.add_task("Third task", "Description for third task")
    
    # Verify all tasks have unique IDs
    task_ids = [task1.id, task2.id, task3.id]
    assert len(task_ids) == len(set(task_ids))  # All IDs should be unique
    
    # Verify all tasks have proper properties
    for task in [task1, task2, task3]:
        assert task.title is not None
        assert task.description is not None
        assert task.completed is False  # Default status
        assert task.id is not None
        assert task.created_at is not None