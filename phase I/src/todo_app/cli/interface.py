"""
CLI interface for the Todo application.
"""
from typing import Optional
from todo_app.services.task_service import TaskService


class CLIInterface:
    """
    Console interface for interacting with the todo application.
    """
    
    def __init__(self, task_service: TaskService):
        """
        Initialize the CLI interface with a task service.
        
        Args:
            task_service (TaskService): The task service to use
        """
        self.task_service = task_service

    def display_menu(self):
        """
        Display the main menu options.
        """
        print("\nTodo App - Main Menu")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("7. Search Tasks")
        print("8. Filter Tasks")
        print("9. Sort Tasks")
        print("10. Exit")

    def add_task(self):
        """
        Add a new task through the CLI.
        """
        title = input("Enter task title: ").strip()
        if not title:
            print("Title cannot be empty!")
            return

        description = input("Enter task description (optional): ").strip()
        
        # Get priority with validation
        while True:
            priority = input("Enter priority (high/medium/low, default: medium): ").strip().lower()
            if not priority:
                priority = "medium"
            if priority in ["high", "medium", "low"]:
                break
            print("Priority must be high/medium/low")
        
        # Get tags
        tags_input = input("Enter tags (comma-separated, optional): ").strip()
        tags = []
        if tags_input:
            tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
        
        try:
            task = self.task_service.add_task(title, description, priority, tags)
            print(f"Task added with ID {task.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def list_tasks(self):
        """
        List all tasks.
        """
        tasks = self.task_service.list_tasks()
        if not tasks:
            print("No tasks found.")
            return

        print("\nTasks:")
        for task in tasks:
            status = "✓" if task.completed else "○"
            priority_indicator = {"high": "H", "medium": "M", "low": "L"}
            print(f"{status} [{task.id}] {task.title} ({priority_indicator[task.priority]} priority)")
            if task.description:
                print(f"    Description: {task.description}")
            if task.tags:
                print(f"    Tags: {', '.join(task.tags)}")
            print(f"    Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")

    def update_task(self):
        """
        Update a task through the CLI.
        """
        try:
            task_id = int(input("Enter task ID to update: "))
        except ValueError:
            print("Invalid task ID!")
            return

        task = self.task_service.get_task(task_id)
        if not task:
            print(f"Task with ID {task_id} not found!")
            return

        print(f"Current task: {task.title}")
        title = input(f"Enter new title (current: {task.title}, press Enter to keep current): ").strip()
        if not title:
            title = task.title

        description = input(f"Enter new description (current: {task.description}, press Enter to keep current): ").strip()
        if not description:
            description = task.description

        # Get new priority with validation
        while True:
            priority = input(f"Enter new priority (high/medium/low, current: {task.priority}, press Enter to keep current): ").strip().lower()
            if not priority:
                priority = task.priority
            if priority in ["high", "medium", "low"]:
                break
            print("Priority must be high/medium/low")
        
        # Get new tags
        tags_input = input(f"Enter new tags (comma-separated, current: {', '.join(task.tags)}, press Enter to keep current): ").strip()
        if tags_input:
            tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()]
        else:
            tags = task.tags

        try:
            updated_task = self.task_service.update_task(task_id, title=title, description=description, priority=priority, tags=tags)
            if updated_task:
                print(f"Task {task_id} updated successfully!")
            else:
                print(f"Failed to update task {task_id}")
        except ValueError as e:
            print(f"Error: {e}")

    def delete_task(self):
        """
        Delete a task through the CLI.
        """
        try:
            task_id = int(input("Enter task ID to delete: "))
        except ValueError:
            print("Invalid task ID!")
            return

        if self.task_service.delete_task(task_id):
            print(f"Task {task_id} deleted successfully!")
        else:
            print(f"Task with ID {task_id} not found!")

    def mark_task_complete(self):
        """
        Mark a task as complete through the CLI.
        """
        try:
            task_id = int(input("Enter task ID to mark complete: "))
        except ValueError:
            print("Invalid task ID!")
            return

        task = self.task_service.mark_task_complete(task_id)
        if task:
            print(f"Task {task_id} marked as complete!")
        else:
            print(f"Task with ID {task_id} not found!")

    def mark_task_incomplete(self):
        """
        Mark a task as incomplete through the CLI.
        """
        try:
            task_id = int(input("Enter task ID to mark incomplete: "))
        except ValueError:
            print("Invalid task ID!")
            return

        task = self.task_service.mark_task_incomplete(task_id)
        if task:
            print(f"Task {task_id} marked as incomplete!")
        else:
            print(f"Task with ID {task_id} not found!")

    def search_tasks(self):
        """
        Search for tasks through the CLI.
        """
        query = input("Enter search query: ").strip()
        if not query:
            print("Search query cannot be empty!")
            return

        results = self.task_service.search_tasks(query)
        
        if not results:
            print("No tasks found matching your criteria.")
            return

        print(f"\nSearch results for '{query}':")
        for task in results:
            status = "✓" if task.completed else "○"
            priority_indicator = {"high": "H", "medium": "M", "low": "L"}
            print(f"{status} [{task.id}] {task.title} ({priority_indicator[task.priority]} priority)")
            if task.description:
                print(f"    Description: {task.description}")
            if task.tags:
                print(f"    Tags: {', '.join(task.tags)}")

    def filter_tasks(self):
        """
        Filter tasks through the CLI.
        """
        print("Filter options (press Enter to skip):")
        completed_input = input("By completion status (completed/incomplete): ").strip().lower()
        completed = None
        if completed_input == "completed":
            completed = True
        elif completed_input == "incomplete":
            completed = False
        
        priority_input = input("By priority (high/medium/low): ").strip().lower()
        priority = priority_input if priority_input in ["high", "medium", "low"] else None
        
        tags_input = input("By tags (comma-separated): ").strip()
        tags = [tag.strip() for tag in tags_input.split(",") if tag.strip()] if tags_input else None

        results = self.task_service.filter_tasks(completed=completed, priority=priority, tags=tags)
        
        if not results:
            print("No tasks found matching your criteria.")
            return

        print("\nFiltered tasks:")
        for task in results:
            status = "✓" if task.completed else "○"
            priority_indicator = {"high": "H", "medium": "M", "low": "L"}
            print(f"{status} [{task.id}] {task.title} ({priority_indicator[task.priority]} priority)")
            if task.description:
                print(f"    Description: {task.description}")
            if task.tags:
                print(f"    Tags: {', '.join(task.tags)}")

    def sort_tasks(self):
        """
        Sort tasks through the CLI.
        """
        print("Sort by:")
        print("1. Priority")
        print("2. Title")
        print("3. Creation Date")
        
        choice = input("Enter your choice (1-3): ").strip()
        sort_by_map = {"1": "priority", "2": "title", "3": "created_at"}
        sort_by = sort_by_map.get(choice, "created_at")
        
        order_input = input("Order (asc/desc, default: desc): ").strip().lower()
        order = "asc" if order_input == "asc" else "desc"

        sorted_tasks = self.task_service.sort_tasks(sort_by=sort_by, order=order)
        
        if not sorted_tasks:
            print("No tasks found.")
            return

        print(f"\nTasks sorted by {sort_by} ({order}):")
        for task in sorted_tasks:
            status = "✓" if task.completed else "○"
            priority_indicator = {"high": "H", "medium": "M", "low": "L"}
            print(f"{status} [{task.id}] {task.title} ({priority_indicator[task.priority]} priority)")
            if task.description:
                print(f"    Description: {task.description}")
            if task.tags:
                print(f"    Tags: {', '.join(task.tags)}")

    def run(self):
        """
        Run the CLI interface.
        """
        print("Welcome to the Todo App!")
        while True:
            self.display_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.list_tasks()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.mark_task_complete()
            elif choice == "6":
                self.mark_task_incomplete()
            elif choice == "7":
                self.search_tasks()
            elif choice == "8":
                self.filter_tasks()
            elif choice == "9":
                self.sort_tasks()
            elif choice == "10":
                print("Goodbye!")
                break
            else:
                print("Invalid choice! Please try again.")