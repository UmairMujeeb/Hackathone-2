import pytest
from todo_app.models.task import Task


def test_unique_id_generation():
    """
    Test that each task receives a unique ID.
    """
    task1 = Task("Task 1")
    task2 = Task("Task 2")
    task3 = Task("Task 3")
    
    # Verify that all IDs are unique
    assert task1.id != task2.id
    assert task2.id != task3.id
    assert task1.id != task3.id
    
    # Verify that IDs are positive integers
    assert isinstance(task1.id, int) and task1.id > 0
    assert isinstance(task2.id, int) and task2.id > 0
    assert isinstance(task3.id, int) and task3.id > 0


def test_sequential_id_generation():
    """
    Test that IDs are generated sequentially starting from 1.
    """
    # Reset the ID counter for testing
    Task._next_id = 1
    
    task1 = Task("Task 1")
    task2 = Task("Task 2")
    task3 = Task("Task 3")
    
    # Verify that IDs are sequential starting from 1
    assert task1.id == 1
    assert task2.id == 2
    assert task3.id == 3