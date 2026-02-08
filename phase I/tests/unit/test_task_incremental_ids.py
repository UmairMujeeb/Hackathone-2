import pytest
from todo_app.models.task import Task


def test_incremental_id_sequence():
    """
    Test that IDs are generated incrementally.
    """
    # Reset the ID counter for testing
    Task._next_id = 1
    
    # Create first task
    task1 = Task("First task")
    assert task1.id == 1
    
    # Create second task
    task2 = Task("Second task")
    assert task2.id == 2
    
    # Create third task
    task3 = Task("Third task")
    assert task3.id == 3
    
    # Verify the sequence
    assert task1.id == 1
    assert task2.id == 2
    assert task3.id == 3


def test_id_sequence_after_multiple_creations():
    """
    Test that the ID sequence continues correctly after multiple task creations.
    """
    # Reset the ID counter for testing
    Task._next_id = 1
    
    # Create 10 tasks
    tasks = []
    for i in range(10):
        task = Task(f"Task {i+1}")
        tasks.append(task)
    
    # Verify that IDs are sequential from 1 to 10
    for i, task in enumerate(tasks, 1):
        assert task.id == i