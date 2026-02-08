"""
Validation utilities for the Todo application.
"""
from typing import Any, List


class ValidationError(Exception):
    """
    Exception raised when validation fails.
    """
    pass


def validate_priority(priority: str) -> bool:
    """
    Validate that the priority is one of the allowed values.
    
    Args:
        priority (str): The priority value to validate
        
    Returns:
        bool: True if valid, raises ValidationError if invalid
    """
    if priority not in ["high", "medium", "low"]:
        raise ValidationError(f"Priority must be high/medium/low, got '{priority}'")
    return True


def validate_task_title(title: str) -> bool:
    """
    Validate that the task title is not empty.
    
    Args:
        title (str): The title to validate
        
    Returns:
        bool: True if valid, raises ValidationError if invalid
    """
    if not title or not title.strip():
        raise ValidationError("Task title cannot be empty")
    return True


def normalize_tags(tags: List[str]) -> List[str]:
    """
    Normalize a list of tags by stripping whitespace and removing empty strings.
    
    Args:
        tags (List[str]): List of tags to normalize
        
    Returns:
        List[str]: Normalized list of tags
    """
    normalized = []
    for tag in tags:
        stripped_tag = tag.strip()
        if stripped_tag:  # Only add non-empty tags
            normalized.append(stripped_tag)
    return normalized