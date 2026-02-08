import pytest
from todo_app.services.task_service import TaskService


def test_task_retrieval_endpoint_integration():
    """
    Integration test for task retrieval functionality.
    """
    service = TaskService()
    
    # Create a task
    created_task = service.add_task("Test task for retrieval", "Description for retrieval test")
    
    # Retrieve the task by ID
    retrieved_task = service.get_task(created_task.id)
    
    # Verify the retrieved task matches the created task
    assert retrieved_task.id == created_task.id
    assert retrieved_task.title == created_task.title
    assert retrieved_task.description == created_task.description
    assert retrieved_task.completed == created_task.completed
    assert retrieved_task.created_at == created_task.created_at


def test_list_all_tasks_endpoint_integration():
    """
    Integration test for listing all tasks functionality.
    """
    service = TaskService()
    
    # Create multiple tasks
    task1 = service.add_task("First task", "Description for first task")
    task2 = service.add_task("Second task", "Description for second task")
    task3 = service.add_task("Third task", "Description for third task")
    
    # List all tasks
    all_tasks = service.list_tasks()
    
    # Verify all tasks are returned
    assert len(all_tasks) == 3
    
    # Verify all created tasks are in the list
    task_ids = [task.id for task in all_tasks]
    assert task1.id in task_ids
    assert task2.id in task_ids
    assert task3.id in task_ids
    
    # Verify each task has all required properties
    for task in all_tasks:
        assert task.id is not None
        assert task.title is not None
        assert task.description is not None
        assert task.completed is not None
        assert task.created_at is not None