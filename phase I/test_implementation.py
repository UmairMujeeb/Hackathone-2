#!/usr/bin/env python3
"""
Test script to verify the enhanced Task model functionality.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '.'))

from src.todo_app.models.task import Task
from src.todo_app.services.task_service import TaskService


def test_task_model_enhancements():
    """
    Test all the enhanced features of the Task model.
    """
    print("Testing Task Model Enhancements...")
    
    # Test 1: Auto-generate unique IDs
    print("\n1. Testing Auto-generate Unique IDs:")
    task1 = Task("First Task")
    task2 = Task("Second Task")
    task3 = Task("Third Task")
    
    print(f"   Task1 ID: {task1.id}")
    print(f"   Task2 ID: {task2.id}")
    print(f"   Task3 ID: {task3.id}")
    
    # Verify IDs are unique and sequential
    assert task1.id == 1, f"Expected ID 1, got {task1.id}"
    assert task2.id == 2, f"Expected ID 2, got {task2.id}"
    assert task3.id == 3, f"Expected ID 3, got {task3.id}"
    print("   ✓ Unique sequential IDs generated correctly")
    
    # Test 2: Set Creation Timestamp
    print("\n2. Testing Creation Timestamp:")
    print(f"   Task1 created at: {task1.created_at}")
    print(f"   Task2 created at: {task2.created_at}")
    print(f"   Task3 created at: {task3.created_at}")
    
    # Verify timestamps exist and are reasonable
    assert task1.created_at is not None, "Task1 created_at should not be None"
    assert task2.created_at is not None, "Task2 created_at should not be None"
    assert task3.created_at is not None, "Task3 created_at should not be None"
    assert task1.created_at <= task2.created_at <= task3.created_at, "Timestamps should be in order"
    print("   ✓ Creation timestamps set correctly")
    
    # Test 3: Default Completed Status
    print("\n3. Testing Default Completed Status:")
    print(f"   Task1 completed: {task1.completed}")
    print(f"   Task2 completed: {task2.completed}")
    print(f"   Task3 completed: {task3.completed}")
    
    # Verify default status is False
    assert task1.completed is False, f"Expected completed=False, got {task1.completed}"
    assert task2.completed is False, f"Expected completed=False, got {task2.completed}"
    assert task3.completed is False, f"Expected completed=False, got {task3.completed}"
    print("   ✓ Default completed status is False")
    
    # Test 4: Task Service functionality
    print("\n4. Testing Task Service:")
    service = TaskService()
    
    # Add tasks via service
    service_task1 = service.add_task("Service Task 1", "Description for service task 1")
    service_task2 = service.add_task("Service Task 2", "Description for service task 2")
    
    print(f"   Service Task1 ID: {service_task1.id}, Completed: {service_task1.completed}")
    print(f"   Service Task2 ID: {service_task2.id}, Completed: {service_task2.completed}")
    
    # Verify service tasks have correct properties
    assert service_task1.id is not None, "Service task should have an ID"
    assert service_task2.id is not None, "Service task should have an ID"
    assert service_task1.completed is False, "Service task should default to completed=False"
    assert service_task2.completed is False, "Service task should default to completed=False"
    print("   ✓ Task service creates tasks with correct properties")
    
    # Test mark complete/incomplete
    marked_task = service.mark_task_complete(service_task1.id)
    print(f"   Marked task as complete: {marked_task.completed}")
    assert marked_task.completed is True, "Task should be marked as complete"
    
    marked_task = service.mark_task_incomplete(service_task1.id)
    print(f"   Marked task as incomplete: {marked_task.completed}")
    assert marked_task.completed is False, "Task should be marked as incomplete"
    print("   ✓ Mark complete/incomplete functionality works")
    
    # Test 5: Dictionary conversion
    print("\n5. Testing Dictionary Conversion:")
    task_dict = task1.to_dict()
    print(f"   Task as dict: {task_dict}")
    
    # Verify all properties are in the dictionary
    assert 'id' in task_dict, "Dictionary should contain 'id'"
    assert 'title' in task_dict, "Dictionary should contain 'title'"
    assert 'description' in task_dict, "Dictionary should contain 'description'"
    assert 'completed' in task_dict, "Dictionary should contain 'completed'"
    assert 'created_at' in task_dict, "Dictionary should contain 'created_at'"
    assert task_dict['id'] == task1.id, "Dictionary ID should match task ID"
    assert task_dict['completed'] == task1.completed, "Dictionary completed should match task completed"
    print("   ✓ Dictionary conversion works correctly")
    
    print("\n🎉 All tests passed! The enhanced Task model is working correctly.")


if __name__ == "__main__":
    test_task_model_enhancements()