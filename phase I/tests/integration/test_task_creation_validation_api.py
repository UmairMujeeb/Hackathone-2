"""
Integration tests for task creation with validation based on spec acceptance criteria.
"""
import pytest
from todo_app.models.task import Task
from todo_app.services.task_service import TaskService
from todo_app.cli.interface import CLIInterface


def test_task_creation_with_invalid_priority():
    """Integration test: creating task with invalid priority should raise error."""
    service = TaskService()
    
    # Attempt to create task with invalid priority
    with pytest.raises(ValueError, match="Priority must be high/medium/low"):
        service.add_task(title="Test task", priority="invalid_priority")


def test_task_creation_with_valid_priority():
    """Integration test: creating task with valid priority should succeed."""
    service = TaskService()
    
    # Create task with valid priority
    task = service.add_task(title="Test task", priority="high")
    assert task.priority == "high"
    
    # Test all valid priorities
    for priority in ["high", "medium", "low"]:
        task = service.add_task(title=f"Task with {priority} priority", priority=priority)
        assert task.priority == priority


def test_task_creation_with_empty_tags():
    """Integration test: creating task with empty tags should result in empty list."""
    service = TaskService()
    
    # Create task with empty tags list
    task = service.add_task(title="Test task", tags=[])
    assert task.tags == []
    
    # Create task with None tags
    task = service.add_task(title="Test task", tags=None)
    assert task.tags == []
    
    # Create task without tags parameter
    task = service.add_task(title="Test task")
    assert task.tags == []


def test_task_creation_with_duplicate_tags():
    """Integration test: creating task with duplicate tags should normalize them."""
    service = TaskService()
    
    # Create task with duplicate tags
    task = service.add_task(title="Test task", tags=["duplicate", "unique", "duplicate"])
    # Should have only unique tags, preserving order of first occurrence
    assert len(task.tags) == 2
    assert "duplicate" in task.tags
    assert "unique" in task.tags
    # Check that the first occurrence's position is maintained
    assert task.tags[0] == "duplicate"
    assert task.tags[1] == "unique"


def test_task_creation_with_special_char_tags():
    """Integration test: creating task with special character tags should work."""
    service = TaskService()
    
    # Create task with tags containing special characters
    task = service.add_task(title="Test task", tags=["tag-with-dash", "tag_with_underscore", "tag.with.dot"])
    assert "tag-with-dash" in task.tags
    assert "tag_with_underscore" in task.tags
    assert "tag.with.dot" in task.tags


def test_task_creation_tag_normalization():
    """Integration test: creating task should normalize tags (remove empty, trim whitespace)."""
    service = TaskService()
    
    # Create task with tags that need normalization
    task = service.add_task(
        title="Test task", 
        tags=["  spaced tag  ", "", "   ", "normal", "\ttab\t", "\nnewline\n"]
    )
    
    # Should have only properly formatted tags
    assert len(task.tags) == 4  # "spaced tag", "normal", "tab", and "newline" should remain
    assert "spaced tag" in task.tags  # Whitespace trimmed
    assert "normal" in task.tags
    assert "tab" in task.tags  # Tab characters stripped but content remains
    assert "newline" in task.tags  # Newline characters stripped but content remains
    # Empty strings and whitespace-only strings should be removed
    assert "" not in task.tags
    assert "   " not in task.tags
    assert "  spaced tag  " not in task.tags  # Original untrimmed version not present


def test_task_update_validation():
    """Integration test: updating task should also validate inputs."""
    service = TaskService()
    
    # Create a valid task first
    task = service.add_task(title="Original task", priority="medium")
    
    # Update with valid priority should work
    updated_task = service.update_task(task.id, priority="high")
    assert updated_task.priority == "high"
    
    # Update with invalid priority should raise error
    with pytest.raises(ValueError, match="Priority must be high/medium/low"):
        service.update_task(task.id, priority="invalid_priority")


def test_cli_task_creation_validation():
    """Integration test: CLI should handle validation properly."""
    service = TaskService()
    cli = CLIInterface(service)
    
    # We can't easily test the interactive CLI directly, but we can verify
    # that the underlying service methods that CLI uses have proper validation
    
    # Test that service methods used by CLI validate properly
    with pytest.raises(ValueError, match="Priority must be high/medium/low"):
        service.add_task(title="Test", priority="invalid")
    
    # Valid creation should work
    task = service.add_task(title="Valid task", priority="high", tags=["test", "valid"])
    assert task.title == "Valid task"
    assert task.priority == "high"
    assert "test" in task.tags
    assert "valid" in task.tags