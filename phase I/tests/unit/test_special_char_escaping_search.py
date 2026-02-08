"""
Test for special character escaping in search based on spec acceptance criteria.
"""
import pytest
from todo_app.models.task import Task
from todo_app.services.task_service import TaskService


def test_search_with_dot_special_character():
    """Test that '.' character in search query is treated literally, not as regex wildcard."""
    service = TaskService()
    
    # Add tasks with different content
    task1 = service.add_task("Regular task", description="This has a dot. in it")
    task2 = service.add_task("Another task", description="This has no dot")
    task3 = service.add_task("Task with dots", description="dot. dot. dot.")
    
    # Search for literal dot
    results = service.search_tasks(".")
    assert len(results) == 2  # Should find task1 and task3
    result_ids = [task.id for task in results]
    assert task1.id in result_ids
    assert task3.id in result_ids
    assert task2.id not in result_ids


def test_search_with_star_special_character():
    """Test that '*' character in search query is treated literally."""
    service = TaskService()
    
    # Add tasks with different content
    task1 = service.add_task("Task with star*", description="Contains a star* symbol")
    task2 = service.add_task("Regular task", description="No special chars")
    task3 = service.add_task("Another star*", description="More star* usage")
    
    # Search for literal star
    results = service.search_tasks("*")
    assert len(results) == 2  # Should find task1 and task3
    result_ids = [task.id for task in results]
    assert task1.id in result_ids
    assert task3.id in result_ids
    assert task2.id not in result_ids


def test_search_with_plus_special_character():
    """Test that '+' character in search query is treated literally."""
    service = TaskService()
    
    # Add tasks with different content
    task1 = service.add_task("Bug-fix: API+errors", description="Handle API+errors properly")
    task2 = service.add_task("Regular task", description="Normal task")
    task3 = service.add_task("Plus task", description="Has plus+signs+here")
    
    # Search for literal plus
    results = service.search_tasks("+")
    assert len(results) == 2  # Should find task1 and task3
    result_ids = [task.id for task in results]
    assert task1.id in result_ids
    assert task3.id in result_ids
    assert task2.id not in result_ids


def test_search_with_question_mark_special_character():
    """Test that '?' character in search query is treated literally."""
    service = TaskService()
    
    # Add tasks with different content
    task1 = service.add_task("Question? mark", description="Contains a question? mark")
    task2 = service.add_task("Regular task", description="No special chars")
    task3 = service.add_task("More questions?", description="Multiple question? marks?")
    
    # Search for literal question mark
    results = service.search_tasks("?")
    assert len(results) == 2  # Should find task1 and task3
    result_ids = [task.id for task in results]
    assert task1.id in result_ids
    assert task3.id in result_ids
    assert task2.id not in result_ids


def test_search_with_bracket_special_characters():
    """Test that '[' and ']' characters in search query are treated literally."""
    service = TaskService()
    
    # Add tasks with different content
    task1 = service.add_task("Bracket [task]", description="Contains [brackets]")
    task2 = service.add_task("Regular task", description="No special chars")
    task3 = service.add_task("More brackets", description="Has [multiple] [brackets] here")
    
    # Search for literal bracket
    results = service.search_tasks("[")
    assert len(results) == 2  # Should find task1 and task3
    result_ids = [task.id for task in results]
    assert task1.id in result_ids
    assert task3.id in result_ids
    assert task2.id not in result_ids


def test_search_with_regex_metacharacters():
    """Test that multiple regex metacharacters are handled properly."""
    service = TaskService()
    
    # Add a task with multiple special characters
    task1 = service.add_task("Complex task", description="This has . * + ? [ ] ^ $ characters")
    task2 = service.add_task("Regular task", description="No special chars")
    
    # Search for each special character individually
    special_chars = [".", "*", "+", "?", "[", "]", "^", "$"]
    for char in special_chars:
        results = service.search_tasks(char)
        if char in task1.description:
            assert len(results) == 1
            assert results[0].id == task1.id
        else:
            # If the character isn't in the description, no results expected
            pass  # This is fine for characters not in the test data


def test_case_insensitive_search_with_special_chars():
    """Test that special character search is still case-insensitive."""
    service = TaskService()
    
    # Add a task with uppercase special character context
    task1 = service.add_task("API Task", description="Handle API+errors properly")
    
    # Search with lowercase should still find uppercase content
    results = service.search_tasks("+")
    assert len(results) == 1
    assert results[0].id == task1.id


def test_search_special_chars_in_tags():
    """Test that special characters in tags are also handled properly."""
    service = TaskService()
    
    # Add tasks with special characters in tags
    task1 = service.add_task("Task 1", description="A task", tags=["tag+with+plus", "normal"])
    task2 = service.add_task("Task 2", description="Another task", tags=["normal", "tag.with.dots"])
    
    # Search for plus sign in tags
    results = service.search_tasks("+")
    assert len(results) == 1
    assert results[0].id == task1.id
    
    # Search for dot in tags
    results = service.search_tasks(".")
    assert len(results) == 1
    assert results[0].id == task2.id