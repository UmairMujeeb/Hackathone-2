"""
Test for stable sort with same priority based on spec acceptance criteria.
"""
import time
from todo_app.models.task import Task
from todo_app.services.task_service import TaskService


def test_stable_sort_same_priority():
    """Test that tasks with the same priority maintain consistent ordering."""
    service = TaskService()
    
    # Add multiple tasks with the same priority
    task1 = service.add_task("First task", priority="high")
    # Small delay to ensure different creation times
    time.sleep(0.01)
    task2 = service.add_task("Second task", priority="high")
    time.sleep(0.01)
    task3 = service.add_task("Third task", priority="high")
    
    # Sort by priority
    sorted_tasks = service.sort_tasks(sort_by="priority")
    
    # All tasks have the same priority, so they should be ordered by creation date
    assert sorted_tasks[0].id == task1.id
    assert sorted_tasks[1].id == task2.id
    assert sorted_tasks[2].id == task3.id


def test_stable_sort_mixed_priorities():
    """Test that stable sort works with mixed priorities."""
    service = TaskService()
    
    # Add tasks with different priorities but some with the same priority
    task1 = service.add_task("Low priority 1", priority="low")
    time.sleep(0.01)
    task2 = service.add_task("High priority 1", priority="high")
    time.sleep(0.01)
    task3 = service.add_task("Low priority 2", priority="low")
    time.sleep(0.01)
    task4 = service.add_task("High priority 2", priority="high")
    
    # Sort by priority (descending)
    sorted_tasks = service.sort_tasks(sort_by="priority", order="desc")
    
    # High priority tasks should come first, ordered by creation date
    # Then low priority tasks, ordered by creation date
    high_tasks = [t for t in sorted_tasks if t.priority == "high"]
    low_tasks = [t for t in sorted_tasks if t.priority == "low"]
    
    # Within each priority group, order should match creation order
    assert high_tasks[0].id == task2.id  # First high priority task created
    assert high_tasks[1].id == task4.id  # Second high priority task created
    
    assert low_tasks[0].id == task1.id   # First low priority task created
    assert low_tasks[1].id == task3.id   # Second low priority task created


def test_stable_sort_same_priority_different_fields():
    """Test that stable sort works when tasks have same priority but different other fields."""
    service = TaskService()
    
    # Add tasks with same priority but different titles/descriptions
    task1 = service.add_task("Alpha task", description="First created", priority="medium")
    time.sleep(0.01)
    task2 = service.add_task("Zeta task", description="Second created", priority="medium")
    time.sleep(0.01)
    task3 = service.add_task("Beta task", description="Third created", priority="medium")
    
    # Sort by priority - all have same priority, so creation order should be maintained
    sorted_tasks = service.sort_tasks(sort_by="priority")
    
    assert sorted_tasks[0].id == task1.id
    assert sorted_tasks[1].id == task2.id
    assert sorted_tasks[2].id == task3.id


def test_stable_sort_ascending_order():
    """Test that stable sort works in ascending order."""
    service = TaskService()
    
    # Add tasks with same priority
    task3 = service.add_task("Third", priority="low")
    time.sleep(0.01)
    task1 = service.add_task("First", priority="low")
    time.sleep(0.01)
    task2 = service.add_task("Second", priority="low")
    
    # Sort by priority in ascending order
    sorted_tasks = service.sort_tasks(sort_by="priority", order="asc")
    
    # Since all have same priority, should be in creation order
    # (which is task3, task1, task2 based on how we added them)
    assert sorted_tasks[0].id == task3.id
    assert sorted_tasks[1].id == task1.id
    assert sorted_tasks[2].id == task2.id


def test_stable_sort_multiple_same_priority_groups():
    """Test stable sort with multiple groups of same priority."""
    service = TaskService()
    
    # Add tasks in a specific order
    high1 = service.add_task("High 1", priority="high")
    time.sleep(0.01)
    med1 = service.add_task("Med 1", priority="medium")
    time.sleep(0.01)
    high2 = service.add_task("High 2", priority="high")
    time.sleep(0.01)
    low1 = service.add_task("Low 1", priority="low")
    time.sleep(0.01)
    med2 = service.add_task("Med 2", priority="medium")
    time.sleep(0.01)
    low2 = service.add_task("Low 2", priority="low")
    
    # Sort by priority descending
    sorted_tasks = service.sort_tasks(sort_by="priority", order="desc")
    
    # Extract IDs for easier checking
    ids = [task.id for task in sorted_tasks]
    
    # High priority tasks should be first, in creation order
    high_ids = [high1.id, high2.id]
    assert ids[0:2] == high_ids
    
    # Medium priority tasks next, in creation order
    med_ids = [med1.id, med2.id]
    assert ids[2:4] == med_ids
    
    # Low priority tasks last, in creation order
    low_ids = [low1.id, low2.id]
    assert ids[4:6] == low_ids