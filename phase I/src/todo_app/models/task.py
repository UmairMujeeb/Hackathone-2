"""
Task model with enhanced features for priority, tags, and timestamps.
"""
from datetime import datetime
from typing import List, Optional


class Task:
    """
    Represents a single todo item with properties: id, title, description, completed, created_at, priority, tags, due_date.
    """
    
    # Class variable to track the next available ID
    _next_id = 1

    def __init__(self, title: str, description: str = "", priority: str = "medium", tags: Optional[List[str]] = None, completed: bool = False, due_date: Optional[datetime] = None):
        """
        Initialize a new task with the provided properties.
        
        Args:
            title (str): The task title
            description (str, optional): The task description. Defaults to "".
            priority (str, optional): The priority level. Defaults to "medium".
            tags (List[str], optional): List of tags. Defaults to [].
            completed (bool, optional): Completion status. Defaults to False.
            due_date (datetime, optional): Optional due date. Defaults to None.
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")
        
        # Validate priority value
        if priority not in ["high", "medium", "low"]:
            raise ValueError("Priority must be high/medium/low")

        # Normalize tags (remove empty strings, strip whitespace, remove duplicates while preserving order)
        normalized_tags = []
        if tags:
            seen_tags = set()  # To track duplicates
            for tag in tags:
                stripped_tag = tag.strip()
                if stripped_tag and stripped_tag not in seen_tags:  # Only add non-empty, non-duplicate tags
                    normalized_tags.append(stripped_tag)
                    seen_tags.add(stripped_tag)

        self.id = Task._next_id
        Task._next_id += 1
        self.title = title
        self.description = description
        self.completed = completed
        self.created_at = datetime.now()
        self.priority = priority
        self.tags = normalized_tags
        self.due_date = due_date

    def to_dict(self) -> dict:
        """
        Convert the task to a dictionary representation.
        
        Returns:
            dict: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat(),
            "priority": self.priority,
            "tags": self.tags,
            "due_date": self.due_date.isoformat() if self.due_date else None
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Task':
        """
        Create a Task instance from a dictionary representation.

        Args:
            data (dict): Dictionary representation of a task

        Returns:
            Task: Task instance
        """
        # Handle potential missing fields in older data
        title = data.get("title", "")
        description = data.get("description", "")
        completed = data.get("completed", False)
        priority = data.get("priority", "medium")
        tags = data.get("tags", [])
        due_date_str = data.get("due_date", None)

        # Parse created_at if present
        created_at_str = data.get("created_at", None)
        created_at = datetime.now()  # Default to now if not in data
        if created_at_str:
            try:
                created_at = datetime.fromisoformat(created_at_str.replace('Z', '+00:00'))
            except ValueError:
                # If parsing fails, use current time
                created_at = datetime.now()

        # Parse due_date if present
        due_date = None
        if due_date_str:
            try:
                due_date = datetime.fromisoformat(due_date_str.replace('Z', '+00:00'))
            except ValueError:
                # If parsing fails, keep as None
                due_date = None

        # Create task instance with all parameters
        task = cls(title=title, description=description, priority=priority, tags=tags, completed=completed, due_date=due_date)

        # Set the ID from the data
        task.id = data["id"]

        # Set the created_at from the data
        task.created_at = created_at

        # Update the next ID if necessary to avoid conflicts
        if task.id >= Task._next_id:
            Task._next_id = task.id + 1

        return task