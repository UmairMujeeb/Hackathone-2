"""
Test for secondary sort by creation date based on spec acceptance criteria.
"""
import time
from todo_app.models.task import Task
from todo_app.services.task_service import TaskService


def test_secondary_sort_by_creation_date():
    """Test that creation date is used as secondary sort criterion."""
    service = TaskService()
    
    # Add tasks with same priority but different creation times
    task3 = service.add_task("Third created", priority="high")
    time.sleep(0.01)  # Small delay to ensure different timestamps
    task1 = service.add_task("First created", priority="high")
    time.sleep(0.01)
    task2 = service.add_task("Second created", priority="high")
    
    # Sort by priority - since all have same priority, creation date should be secondary
    sorted_tasks = service.sort_tasks(sort_by="priority")
    
    # Should be ordered by creation date: task3 (earliest), task1, task2 (latest)
    assert sorted_tasks[0].id == task3.id  # Created first
    assert sorted_tasks[1].id == task1.id  # Created second
    assert sorted_tasks[2].id == task2.id  # Created third


def test_secondary_sort_different_sort_fields():
    """Test that creation date is used as secondary sort for different sort fields."""
    service = TaskService()
    
    # Add tasks with same title (so title sorting would be equal) but different creation times
    task3 = service.add_task("Same title", priority="low")
    time.sleep(0.01)
    task1 = service.add_task("Same title", priority="high")
    time.sleep(0.01)
    task2 = service.add_task("Same title", priority="medium")
    
    # Sort by title - since all titles are the same, creation date should be secondary
    sorted_tasks = service.sort_tasks(sort_by="title")
    
    # Should be ordered by creation date regardless of priority
    assert sorted_tasks[0].id == task3.id  # Created first
    assert sorted_tasks[1].id == task1.id  # Created second
    assert sorted_tasks[2].id == task2.id  # Created third


def test_secondary_sort_descending():
    """Test secondary sort with descending order."""
    service = TaskService()
    
    # Add tasks with same priority but different creation times
    task3 = service.add_task("Third created", priority="medium")
    time.sleep(0.01)
    task1 = service.add_task("First created", priority="medium")
    time.sleep(0.01)
    task2 = service.add_task("Second created", priority="medium")
    
    # Sort by priority descending - since all have same priority, creation date should be secondary (also descending)
    sorted_tasks = service.sort_tasks(sort_by="priority", order="desc")
    
    # Should be ordered by priority first (all same), then by creation date descending
    # Most recent first: task2, task1, task3
    assert sorted_tasks[0].id == task2.id  # Created last/most recent
    assert sorted_tasks[1].id == task1.id  # Created in middle
    assert sorted_tasks[2].id == task3.id  # Created first/earliest


def test_secondary_sort_with_mixed_priorities():
    """Test secondary sort when some tasks have same priority and others don't."""
    service = TaskService()
    
    # Add tasks with mixed priorities and creation times
    low2 = service.add_task("Low 2nd", priority="low")
    time.sleep(0.01)
    high1 = service.add_task("High 1st", priority="high")
    time.sleep(0.01)
    low1 = service.add_task("Low 1st", priority="low")
    time.sleep(0.01)
    high2 = service.add_task("High 2nd", priority="high")
    
    # Sort by priority descending
    sorted_tasks = service.sort_tasks(sort_by="priority", order="desc")
    
    # High priority tasks first, ordered by creation date
    # Then low priority tasks, ordered by creation date
    assert sorted_tasks[0].id == high1.id  # High priority, created first
    assert sorted_tasks[1].id == high2.id  # High priority, created second
    assert sorted_tasks[2].id == low1.id   # Low priority, created first
    assert sorted_tasks[3].id == low2.id   # Low priority, created second


def test_secondary_sort_title_same_priority():
    """Test that when priority is the same and we sort by title, creation date is still secondary."""
    service = TaskService()
    
    # Add tasks with same priority but different titles and creation times
    task_c = service.add_task("Charlie", priority="medium")
    time.sleep(0.01)
    task_a = service.add_task("Alpha", priority="medium")
    time.sleep(0.01)
    task_b = service.add_task("Bravo", priority="medium")
    
    # Sort by title - should be alphabetical, with creation date as tiebreaker if titles were equal
    sorted_tasks = service.sort_tasks(sort_by="title")
    
    # Should be alphabetical: Alpha, Bravo, Charlie
    assert sorted_tasks[0].id == task_a.id  # "Alpha" comes first alphabetically
    assert sorted_tasks[1].id == task_b.id  # "Bravo" comes second
    assert sorted_tasks[2].id == task_c.id  # "Charlie" comes third
    
    # Now add tasks with identical titles to test tiebreaker
    service = TaskService()  # Fresh service
    task_z1 = service.add_task("Same Title", priority="high")
    time.sleep(0.01)
    task_z2 = service.add_task("Same Title", priority="high")
    time.sleep(0.01)
    task_z3 = service.add_task("Same Title", priority="high")
    
    sorted_tasks = service.sort_tasks(sort_by="title")
    
    # All have same title and priority, so creation date should determine order
    assert sorted_tasks[0].id == task_z1.id  # Created first
    assert sorted_tasks[1].id == task_z2.id  # Created second
    assert sorted_tasks[2].id == task_z3.id  # Created third