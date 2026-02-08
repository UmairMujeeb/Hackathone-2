"""
Task service to manage tasks with enhanced features.
"""
from typing import List, Optional, Dict, Any
from ..models.task import Task


class TaskService:
    """
    Service class to manage tasks with business logic.
    """
    
    def __init__(self):
        """
        Initialize the TaskService with an empty in-memory storage.
        """
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1

    def add_task(self, title: str, description: str = "", priority: str = "medium", tags: Optional[List[str]] = None) -> Task:
        """
        Add a new task with the specified properties.
        
        Args:
            title (str): The task title
            description (str, optional): The task description. Defaults to "".
            priority (str, optional): The priority level. Defaults to "medium".
            tags (List[str], optional): List of tags. Defaults to [].
            
        Returns:
            Task: The created task
        """
        # Validate priority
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

        # Create the task
        task = Task(title=title, description=description, priority=priority, tags=normalized_tags)
        
        # Store the task
        self._tasks[task.id] = task
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.
        
        Args:
            task_id (int): The task ID
            
        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def list_tasks(self) -> List[Task]:
        """
        List all tasks.
        
        Returns:
            List[Task]: List of all tasks
        """
        return list(self._tasks.values())

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None, 
                   priority: Optional[str] = None, tags: Optional[List[str]] = None, 
                   completed: Optional[bool] = None) -> Optional[Task]:
        """
        Update a task's properties.
        
        Args:
            task_id (int): The task ID
            title (str, optional): New title if provided
            description (str, optional): New description if provided
            priority (str, optional): New priority if provided
            tags (List[str], optional): New tags if provided
            completed (bool, optional): New completion status if provided
            
        Returns:
            Optional[Task]: Updated task if found, None otherwise
        """
        task = self._tasks.get(task_id)
        if not task:
            return None
        
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        if priority is not None:
            if priority not in ["high", "medium", "low"]:
                raise ValueError("Priority must be high/medium/low")
            task.priority = priority
        if tags is not None:
            # Normalize tags (remove empty strings, strip whitespace, remove duplicates while preserving order)
            normalized_tags = []
            seen_tags = set()  # To track duplicates
            for tag in tags:
                stripped_tag = tag.strip()
                if stripped_tag and stripped_tag not in seen_tags:  # Only add non-empty, non-duplicate tags
                    normalized_tags.append(stripped_tag)
                    seen_tags.add(stripped_tag)
            task.tags = normalized_tags
        if completed is not None:
            task.completed = completed
            
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id (int): The task ID
            
        Returns:
            bool: True if task was deleted, False if not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def mark_task_complete(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as complete.
        
        Args:
            task_id (int): The task ID
            
        Returns:
            Optional[Task]: Updated task if found, None otherwise
        """
        task = self._tasks.get(task_id)
        if task:
            task.completed = True
        return task

    def mark_task_incomplete(self, task_id: int) -> Optional[Task]:
        """
        Mark a task as incomplete.
        
        Args:
            task_id (int): The task ID
            
        Returns:
            Optional[Task]: Updated task if found, None otherwise
        """
        task = self._tasks.get(task_id)
        if task:
            task.completed = False
        return task

    def search_tasks(self, query: str) -> List[Task]:
        """
        Search tasks by keyword in title, description, or tags.

        Args:
            query (str): The search query

        Returns:
            List[Task]: List of tasks matching the query
        """
        import re
        # Escape special characters in the query to prevent regex issues
        escaped_query = re.escape(query.lower())

        results = []
        for task in self._tasks.values():
            # Check if query matches in title, description, or tags
            # Use re.search to properly match the escaped query
            if (re.search(escaped_query, task.title.lower()) or
                re.search(escaped_query, task.description.lower()) or
                any(re.search(escaped_query, tag.lower()) for tag in task.tags)):
                results.append(task)

        return results

    def filter_tasks(self, completed: Optional[bool] = None, priority: Optional[str] = None, 
                     tags: Optional[List[str]] = None) -> List[Task]:
        """
        Filter tasks by completion status, priority, or tags.
        
        Args:
            completed (bool, optional): Filter by completion status
            priority (str, optional): Filter by priority level
            tags (List[str], optional): Filter by tags (any of the tags must match)
            
        Returns:
            List[Task]: List of tasks matching the filter criteria
        """
        results = list(self._tasks.values())
        
        if completed is not None:
            results = [task for task in results if task.completed == completed]
        
        if priority is not None:
            if priority in ["high", "medium", "low"]:
                results = [task for task in results if task.priority == priority]
        
        if tags is not None and len(tags) > 0:
            # Filter by tags (any of the provided tags must match)
            # Normalize the filter tags the same way as task tags
            normalized_filter_tags = []
            seen_filter_tags = set()
            for tag in tags:
                stripped_tag = tag.strip().lower()
                if stripped_tag and stripped_tag not in seen_filter_tags:
                    normalized_filter_tags.append(stripped_tag)
                    seen_filter_tags.add(stripped_tag)

            if normalized_filter_tags:
                results = [task for task in results if
                          any(tag.lower() in normalized_filter_tags for tag in task.tags)]
        
        return results

    def sort_tasks(self, sort_by: str = "created_at", order: str = "desc") -> List[Task]:
        """
        Sort tasks by specified criteria.
        
        Args:
            sort_by (str): Field to sort by ("priority", "title", "created_at"). Default: "created_at"
            order (str): Sort order ("asc", "desc"). Default: "desc"
            
        Returns:
            List[Task]: List of tasks sorted according to criteria
        """
        # Define priority ordering (high > medium > low)
        priority_order = {"high": 3, "medium": 2, "low": 1}
        
        if sort_by == "priority":
            # Sort by priority value with creation date as secondary sort (for stability)
            # Secondary sort (creation date) is always ascending to maintain stability
            if order == "desc":
                # Sort priority descending, creation date ascending (for stability)
                sorted_tasks = sorted(self._tasks.values(), key=lambda t: t.created_at)  # First by date (asc)
                sorted_tasks = sorted(sorted_tasks, key=lambda t: priority_order[t.priority], reverse=True)  # Then by priority (desc), stable
            else:
                # Sort priority ascending, creation date ascending (for stability)
                sorted_tasks = sorted(self._tasks.values(), key=lambda t: t.created_at)  # First by date (asc)
                sorted_tasks = sorted(sorted_tasks, key=lambda t: priority_order[t.priority])  # Then by priority (asc), stable
        elif sort_by == "title":
            # Sort alphabetically by title with creation date as secondary sort (for stability)
            # Secondary sort (creation date) is always ascending to maintain stability
            if order == "desc":
                # Sort title descending, creation date ascending (for stability)
                sorted_tasks = sorted(self._tasks.values(), key=lambda t: t.created_at)  # First by date (asc)
                sorted_tasks = sorted(sorted_tasks, key=lambda t: t.title.lower(), reverse=True)  # Then by title (desc), stable
            else:
                # Sort title ascending, creation date ascending (for stability)
                sorted_tasks = sorted(self._tasks.values(), key=lambda t: t.created_at)  # First by date (asc)
                sorted_tasks = sorted(sorted_tasks, key=lambda t: t.title.lower())  # Then by title (asc), stable
        elif sort_by == "created_at":
            # Sort by creation date only
            sorted_tasks = sorted(self._tasks.values(),
                                 key=lambda t: t.created_at,
                                 reverse=(order == "desc"))
        else:
            # Default to sorting by creation date
            sorted_tasks = sorted(self._tasks.values(), 
                                 key=lambda t: t.created_at,
                                 reverse=(order == "desc"))
        
        return sorted_tasks