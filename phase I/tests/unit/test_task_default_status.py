import pytest
from todo_app.models.task import Task


def test_default_completed_status():
    """
    Test that new tasks default to completed=False status.
    """
    task = Task("Test task with default status")
    
    # Verify that the completed status is False by default
    assert task.completed is False


def test_multiple_new_tasks_have_default_status():
    """
    Test that multiple new tasks all default to completed=False.
    """
    task1 = Task("First task")
    task2 = Task("Second task")
    task3 = Task("Third task")
    
    # All should have completed=False by default
    assert task1.completed is False
    assert task2.completed is False
    assert task3.completed is False