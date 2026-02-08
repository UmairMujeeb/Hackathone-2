from typing import Dict, List, Optional, Any
from todo_app.models.task import Task


class InMemoryStorage:
    """
    In-memory storage implementation using a dictionary to store tasks.
    """
    
    def __init__(self):
        """
        Initialize the in-memory storage with an empty dictionary.
        """
        self._storage: Dict[int, Task] = {}

    def save_task(self, task: Task) -> Task:
        """
        Save a task to the in-memory storage.
        
        Args:
            task (Task): The task to save
            
        Returns:
            Task: The saved task
        """
        self._storage[task.id] = task
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID from the in-memory storage.
        
        Args:
            task_id (int): The task ID
            
        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        return self._storage.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks from the in-memory storage.
        
        Returns:
            List[Task]: List of all tasks
        """
        return list(self._storage.values())

    def update_task(self, task_id: int, **updates) -> Optional[Task]:
        """
        Update a task in the in-memory storage.
        
        Args:
            task_id (int): The task ID
            **updates: The fields to update
            
        Returns:
            Optional[Task]: The updated task if found, None otherwise
        """
        task = self._storage.get(task_id)
        if task:
            for key, value in updates.items():
                if hasattr(task, key):
                    setattr(task, key, value)
            return task
        return None

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from the in-memory storage.
        
        Args:
            task_id (int): The task ID
            
        Returns:
            bool: True if task was deleted, False if not found
        """
        if task_id in self._storage:
            del self._storage[task_id]
            return True
        return False

    def clear_all(self):
        """
        Clear all tasks from the in-memory storage.
        """
        self._storage.clear()