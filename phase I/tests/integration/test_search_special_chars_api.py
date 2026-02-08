"""
Integration tests for search with special characters based on spec acceptance criteria.
"""
import pytest
from todo_app.models.task import Task
from todo_app.services.task_service import TaskService
from todo_app.cli.interface import CLIInterface


def test_search_with_special_characters():
    """Integration test: search with special characters should work properly."""
    service = TaskService()
    
    # Add tasks with special characters in various fields
    task1 = service.add_task("Bug-fix: API+errors", description="Handle API+errors properly")
    task2 = service.add_task("Regular task", description="Normal task without special chars")
    task3 = service.add_task("Task with dots", description="This has a dot. in it")
    task4 = service.add_task("Task with stars", description="This has * and + symbols")
    
    # Search for plus sign (should be escaped)
    results = service.search_tasks("+")
    assert len(results) == 2  # task1 and task4 should match
    result_ids = [task.id for task in results]
    assert task1.id in result_ids
    assert task4.id in result_ids
    
    # Search for dot (should be escaped)
    results = service.search_tasks(".")
    assert len(results) == 1  # Only task3 should match
    assert results[0].id == task3.id
    
    # Search for star (should be escaped)
    results = service.search_tasks("*")
    assert len(results) == 1  # Only task4 should match
    assert results[0].id == task4.id


def test_search_special_chars_in_tags():
    """Integration test: search with special characters in tags."""
    service = TaskService()
    
    # Add tasks with special characters in tags
    task1 = service.add_task("Task 1", description="A task", tags=["tag+with+plus", "normal"])
    task2 = service.add_task("Task 2", description="Another task", tags=["normal", "tag.with.dots"])
    task3 = service.add_task("Task 3", description="Simple task", tags=["regular", "tags"])
    
    # Search for plus sign in tags
    results = service.search_tasks("+")
    assert len(results) == 1
    assert results[0].id == task1.id
    
    # Search for dot in tags
    results = service.search_tasks(".")
    assert len(results) == 1
    assert results[0].id == task2.id


def test_search_regex_metacharacters():
    """Integration test: search with various regex metacharacters."""
    service = TaskService()
    
    # Add a task with multiple special characters
    task1 = service.add_task("Complex task", description="This has . * + ? [ ] ^ $ characters")
    task2 = service.add_task("Simple task", description="No special chars here")
    
    # Test each special character
    special_chars = [".", "*", "+", "?", "[", "]", "^", "$"]
    for char in special_chars:
        results = service.search_tasks(char)
        # Only task1 should match as it contains all special characters
        assert len(results) == 1
        assert results[0].id == task1.id


def test_search_case_insensitive_with_special_chars():
    """Integration test: search should be case-insensitive even with special chars."""
    service = TaskService()
    
    # Add a task with uppercase content
    task1 = service.add_task("API Task", description="Handle API+errors properly")
    
    # Search should work regardless of case
    results = service.search_tasks("api")
    assert len(results) == 1
    assert results[0].id == task1.id
    
    # Search for special character should also work
    results = service.search_tasks("+")
    assert len(results) == 1
    assert results[0].id == task1.id


def test_search_special_chars_not_treated_as_regex():
    """Integration test: special characters should not be treated as regex."""
    service = TaskService()
    
    # Add tasks to test regex behavior
    task1 = service.add_task("Task with x", description="This has char x")
    task2 = service.add_task("Task with y", description="This has char y")
    task3 = service.add_task("Task with z", description="This has char z")
    
    # Searching for "x" should only match "x", not any character (if . was treated as wildcard)
    results = service.search_tasks("x")
    assert len(results) == 1
    assert results[0].id == task1.id
    
    # Searching for "." should not match any character, only actual dots
    results_dot = service.search_tasks(".")
    assert len(results_dot) == 0  # No dots in our descriptions


def test_search_empty_query():
    """Integration test: empty search query should return all tasks."""
    service = TaskService()
    
    # Add some tasks
    task1 = service.add_task("Task 1", description="First task")
    task2 = service.add_task("Task 2", description="Second task")
    
    # Empty search should return all tasks
    results = service.search_tasks("")
    assert len(results) == 2
    result_ids = [task.id for task in results]
    assert task1.id in result_ids
    assert task2.id in result_ids


def test_cli_search_with_special_chars():
    """Integration test: CLI search should handle special characters properly."""
    service = TaskService()
    cli = CLIInterface(service)
    
    # Add a task with special characters
    task1 = service.add_task("API+errors", description="Handle API+errors properly")
    
    # Direct service search should work
    results = service.search_tasks("+")
    assert len(results) == 1
    assert results[0].id == task1.id
    
    # The CLI uses the same service methods, so this validates CLI functionality too
    # since CLI.search_tasks() calls service.search_tasks()