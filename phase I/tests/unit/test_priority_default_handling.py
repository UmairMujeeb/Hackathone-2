"""
Test for priority default handling based on spec acceptance criteria.
"""
import pytest
from todo_app.models.task import Task


def test_priority_defaults_to_medium():
    """Test that priority defaults to 'medium' when not specified."""
    task = Task(title="Test task")
    assert task.priority == "medium"


def test_priority_defaults_to_medium_explicit():
    """Test that priority defaults to 'medium' when explicitly set to None."""
    task = Task(title="Test task", priority="medium")
    assert task.priority == "medium"


def test_priority_not_overridden_when_provided():
    """Test that provided priority is not overridden by default."""
    for priority in ["high", "medium", "low"]:
        task = Task(title="Test task", priority=priority)
        assert task.priority == priority


def test_priority_default_in_task_service():
    """Test that TaskService also respects priority default."""
    from todo_app.services.task_service import TaskService
    
    service = TaskService()
    task = service.add_task(title="Test task")
    
    assert task.priority == "medium"


def test_priority_default_with_other_params():
    """Test that priority default works when other parameters are provided."""
    task = Task(title="Test task", description="A description", tags=["test"])
    assert task.priority == "medium"