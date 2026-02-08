"""
Test for invalid priority validation based on spec acceptance criteria.
"""
import pytest
from todo_app.models.task import Task


def test_invalid_priority_raises_value_error():
    """Test that creating a task with invalid priority raises ValueError."""
    with pytest.raises(ValueError, match="Priority must be high/medium/low"):
        Task(title="Test task", priority="invalid")


def test_invalid_priority_update_raises_value_error():
    """Test that updating a task with invalid priority raises ValueError."""
    task = Task(title="Test task", priority="medium")
    
    from todo_app.services.task_service import TaskService
    service = TaskService()
    service._tasks[task.id] = task
    
    with pytest.raises(ValueError, match="Priority must be high/medium/low"):
        service.update_task(task.id, priority="invalid")


def test_valid_priorities_do_not_raise_error():
    """Test that valid priority values do not raise an error."""
    valid_priorities = ["high", "medium", "low"]
    
    for priority in valid_priorities:
        task = Task(title="Test task", priority=priority)
        assert task.priority == priority


def test_case_sensitive_priority_validation():
    """Test that priority validation is case-sensitive."""
    invalid_priorities = ["High", "HIGH", "Medium", "MEDIUM", "Low", "LOW", "hIgH"]
    
    for priority in invalid_priorities:
        with pytest.raises(ValueError, match="Priority must be high/medium/low"):
            Task(title="Test task", priority=priority)


def test_empty_priority_raises_value_error():
    """Test that empty priority string raises ValueError."""
    with pytest.raises(ValueError, match="Priority must be high/medium/low"):
        Task(title="Test task", priority="")


def test_none_priority_raises_value_error():
    """Test that None priority raises ValueError."""
    with pytest.raises(ValueError, match="Priority must be high/medium/low"):
        Task(title="Test task", priority=None)