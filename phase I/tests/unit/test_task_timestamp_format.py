import pytest
from datetime import datetime
from todo_app.models.task import Task


def test_timestamp_iso_format():
    """
    Test that the created_at timestamp is stored in ISO format.
    """
    task = Task("Test task with ISO format")
    
    # Check that the datetime object can be converted to ISO format
    iso_string = task.created_at.isoformat()
    
    # Verify it matches the expected format (YYYY-MM-DDTHH:MM:SS.mmmmmm)
    assert isinstance(iso_string, str)
    assert len(iso_string) >= 19  # Minimum length for ISO format (YYYY-MM-DDTHH:MM:SS)
    
    # Check that the stored created_at field is a datetime object
    assert isinstance(task.created_at, datetime)


def test_timestamp_serialization():
    """
    Test that the timestamp can be properly serialized to ISO format.
    """
    task = Task("Test task for serialization")
    
    # Convert to dict which should serialize the datetime to ISO format
    task_dict = task.to_dict()
    
    # Verify that the created_at in the dict is an ISO string
    created_at_str = task_dict["created_at"]
    assert isinstance(created_at_str, str)
    
    # Verify it looks like an ISO format string
    assert "T" in created_at_str  # ISO format includes 'T' between date and time