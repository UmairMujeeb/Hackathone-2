"""
Test for wildcard character handling based on spec acceptance criteria.
"""
import pytest
from todo_app.models.task import Task
from todo_app.services.task_service import TaskService


def test_wildcard_chars_escaped_in_search():
    """Test that wildcard characters like ., *, +, ? are escaped in search."""
    service = TaskService()
    
    # Add tasks with content that includes wildcard characters
    task1 = service.add_task("Task with dot", description="This has a literal . in it")
    task2 = service.add_task("Task with star", description="This has a literal * in it")
    task3 = service.add_task("Task with plus", description="This has a literal + in it")
    task4 = service.add_task("Task with question", description="This has a literal ? in it")
    
    # Search for literal characters (they should be escaped, so match literally)
    results_dot = service.search_tasks(".")
    assert len(results_dot) == 1
    assert results_dot[0].id == task1.id
    
    results_star = service.search_tasks("*")
    assert len(results_star) == 1
    assert results_star[0].id == task2.id
    
    results_plus = service.search_tasks("+")
    assert len(results_plus) == 1
    assert results_plus[0].id == task3.id
    
    results_question = service.search_tasks("?")
    assert len(results_question) == 1
    assert results_question[0].id == task4.id


def test_dot_char_does_not_match_any_char():
    """Test that '.' in search doesn't match any character (should be literal)."""
    service = TaskService()
    
    # Add tasks
    task1 = service.add_task("Task A", description="This has char x")
    task2 = service.add_task("Task B", description="This has char y")
    task3 = service.add_task("Task C", description="This has char z")
    
    # Searching for "x" should only match task with "x", not any character
    results = service.search_tasks("x")
    assert len(results) == 1
    assert results[0].id == task1.id
    
    # Searching for "." should not match any character, only actual dots
    results_dot = service.search_tasks(".")
    assert len(results_dot) == 0  # No dots in our descriptions


def test_star_char_does_not_match_zero_or_more():
    """Test that '*' in search doesn't match zero or more pattern (should be literal)."""
    service = TaskService()
    
    # Add tasks
    task1 = service.add_task("Task with star", description="This has a * character")
    task2 = service.add_task("Task without star", description="This has no special char")
    
    # Searching for "*" should only match the literal star
    results = service.search_tasks("*")
    assert len(results) == 1
    assert results[0].id == task1.id


def test_plus_char_does_not_match_one_or_more():
    """Test that '+' in search doesn't match one or more pattern (should be literal)."""
    service = TaskService()
    
    # Add tasks
    task1 = service.add_task("API+errors", description="Handle API+errors properly")
    task2 = service.add_task("Regular task", description="Normal task")
    
    # Searching for "+" should only match the literal plus
    results = service.search_tasks("+")
    assert len(results) == 1
    assert results[0].id == task1.id


def test_question_char_does_not_match_zero_or_one():
    """Test that '?' in search doesn't match zero or one pattern (should be literal)."""
    service = TaskService()
    
    # Add tasks
    task1 = service.add_task("Question?", description="Contains a question? mark")
    task2 = service.add_task("Regular task", description="Normal task")
    
    # Searching for "?" should only match the literal question mark
    results = service.search_tasks("?")
    assert len(results) == 1
    assert results[0].id == task1.id


def test_bracket_chars_escaped():
    """Test that bracket characters [ and ] are treated literally."""
    service = TaskService()
    
    # Add tasks with bracket characters
    task1 = service.add_task("Bracket task", description="Contains [brackets] here")
    task2 = service.add_task("Regular task", description="No special chars")
    
    # Searching for "[" should only match the literal bracket
    results = service.search_tasks("[")
    assert len(results) == 1
    assert results[0].id == task1.id
    
    # Searching for "]" should only match the literal bracket
    results = service.search_tasks("]")
    assert len(results) == 1
    assert results[0].id == task1.id


def test_caret_and_dollar_escaped():
    """Test that ^ and $ are treated literally (not as start/end of line)."""
    service = TaskService()
    
    # Add tasks with ^ and $ characters
    task1 = service.add_task("Start symbol", description="Has ^ symbol at start")
    task2 = service.add_task("End symbol", description="Has $ symbol at end")
    
    # Searching for "^" should only match the literal caret
    results = service.search_tasks("^")
    assert len(results) == 1
    assert results[0].id == task1.id
    
    # Searching for "$" should only match the literal dollar
    results = service.search_tasks("$")
    assert len(results) == 1
    assert results[0].id == task2.id