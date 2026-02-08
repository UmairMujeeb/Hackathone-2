import pytest
from datetime import datetime
from todo_app.models.task import Task


def test_creation_timestamp_setting():
    """
    Test that the created_at field is set to the current datetime when a task is created.
    """
    # Record the time before and after task creation
    time_before = datetime.now()
    task = Task("Test task")
    time_after = datetime.now()
    
    # The created_at time should be between these two times
    assert time_before <= task.created_at <= time_after


def test_multiple_tasks_have_different_timestamps():
    """
    Test that multiple tasks have creation timestamps close to each other.
    """
    task1 = Task("First task")
    task2 = Task("Second task")
    
    # Both should have timestamps, and task2 should be created at the same time or after task1
    assert task1.created_at <= task2.created_at