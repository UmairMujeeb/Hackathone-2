"""
Test for duplicate tag normalization based on spec acceptance criteria.
"""
import pytest
from todo_app.models.task import Task


def test_duplicate_tags_removed():
    """Test that duplicate tags are removed from the list."""
    task = Task(title="Test task", tags=["duplicate", "unique", "duplicate", "another", "duplicate"])
    # Should have only unique tags
    expected = ["duplicate", "unique", "another"]
    # Check that all expected tags are present
    assert len(task.tags) == 3
    assert "duplicate" in task.tags
    assert "unique" in task.tags
    assert "another" in task.tags
    # Check the order is preserved (first occurrence)
    assert task.tags.index("duplicate") == 0  # First occurrence stays
    assert task.tags.index("unique") == 1
    assert task.tags.index("another") == 2


def test_duplicate_tags_case_sensitive():
    """Test that duplicate tag detection is case-sensitive."""
    task = Task(title="Test task", tags=["Duplicate", "duplicate", "DUPLICATE"])
    # All should be kept since they differ in case
    assert len(task.tags) == 3
    assert "Duplicate" in task.tags
    assert "duplicate" in task.tags
    assert "DUPLICATE" in task.tags


def test_duplicate_tags_in_task_service():
    """Test that TaskService properly handles duplicate tags."""
    from todo_app.services.task_service import TaskService
    
    service = TaskService()
    task = service.add_task(title="Test task", tags=["duplicate", "unique", "duplicate"])
    
    # Should have only unique tags
    assert len(task.tags) == 2
    assert "duplicate" in task.tags
    assert "unique" in task.tags


def test_duplicate_tags_after_update():
    """Test that updating with duplicate tags works correctly."""
    from todo_app.services.task_service import TaskService
    
    service = TaskService()
    task = service.add_task(title="Test task", tags=["existing", "tags"])
    
    # Update with duplicate tags
    updated_task = service.update_task(task.id, tags=["duplicate", "unique", "duplicate"])
    assert len(updated_task.tags) == 2
    assert "duplicate" in updated_task.tags
    assert "unique" in updated_task.tags


def test_no_duplicates_when_all_unique():
    """Test that no changes occur when all tags are unique."""
    task = Task(title="Test task", tags=["first", "second", "third"])
    expected = ["first", "second", "third"]
    assert task.tags == expected


def test_all_tags_are_duplicates():
    """Test that when all tags are the same, only one remains."""
    task = Task(title="Test task", tags=["same", "same", "same", "same"])
    assert task.tags == ["same"]


def test_mixed_duplicates_and_empty_strings():
    """Test handling of duplicates along with empty strings."""
    task = Task(title="Test task", tags=["duplicate", "", "duplicate", "unique", "", "unique"])
    # After removing empty strings and duplicates, should have ["duplicate", "unique"]
    assert len(task.tags) == 2
    assert "duplicate" in task.tags
    assert "unique" in task.tags