"""
Test for empty tags handling based on spec acceptance criteria.
"""
import pytest
from todo_app.models.task import Task


def test_empty_tags_list_converted_to_empty_list():
    """Test that empty tags list is stored as an empty list."""
    task = Task(title="Test task", tags=[])
    assert task.tags == []


def test_none_tags_converted_to_empty_list():
    """Test that None tags value is converted to an empty list."""
    task = Task(title="Test task", tags=None)
    assert task.tags == []


def test_no_tags_parameter_defaults_to_empty_list():
    """Test that not providing tags parameter defaults to empty list."""
    task = Task(title="Test task")
    assert task.tags == []


def test_empty_tags_in_task_service():
    """Test that TaskService properly handles empty tags."""
    from todo_app.services.task_service import TaskService
    
    service = TaskService()
    
    # Test with empty list
    task1 = service.add_task(title="Test task 1", tags=[])
    assert task1.tags == []
    
    # Test with None
    task2 = service.add_task(title="Test task 2", tags=None)
    assert task2.tags == []
    
    # Test without tags parameter
    task3 = service.add_task(title="Test task 3")
    assert task3.tags == []


def test_empty_tags_after_update():
    """Test that updating with empty tags works correctly."""
    from todo_app.services.task_service import TaskService
    
    service = TaskService()
    task = service.add_task(title="Test task", tags=["existing", "tags"])
    
    # Update with empty tags
    updated_task = service.update_task(task.id, tags=[])
    assert updated_task.tags == []


def test_empty_string_tags_filtered_out():
    """Test that empty string tags are filtered out."""
    task = Task(title="Test task", tags=["valid", "", "another"])
    assert "valid" in task.tags
    assert "another" in task.tags
    assert "" not in task.tags
    assert len(task.tags) == 2


def test_whitespace_only_tags_filtered_out():
    """Test that whitespace-only tags are filtered out."""
    task = Task(title="Test task", tags=["valid", "   ", "\t", "\n", "another"])
    assert "valid" in task.tags
    assert "another" in task.tags
    # Check that no whitespace-only strings remain
    whitespace_tags = [tag for tag in task.tags if tag.strip() == ""]
    assert len(whitespace_tags) == 0
    assert len(task.tags) == 2