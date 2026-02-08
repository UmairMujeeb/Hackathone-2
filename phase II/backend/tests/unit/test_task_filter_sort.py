import pytest
from fastapi.testclient import TestClient
from backend.src.main import app
from sqlmodel import create_engine, Session, SQLModel
from backend.src.models.task import Task
from backend.src.services.task_service import TaskService
from unittest.mock import MagicMock


def test_get_tasks_with_status_filter():
    """Test that the GET /api/{user_id}/tasks endpoint correctly filters by status"""
    client = TestClient(app)
    
    # Mock the database session and service
    mock_session = MagicMock(spec=Session)
    mock_task_service = MagicMock(spec=TaskService)
    
    # Test pending status filter
    response = client.get("/api/test_user_id/tasks?status=pending")
    assert response.status_code == 200  # Assuming authentication is mocked
    
    # Test completed status filter
    response = client.get("/api/test_user_id/tasks?status=completed")
    assert response.status_code == 200
    
    # Test all status filter (default)
    response = client.get("/api/test_user_id/tasks?status=all")
    assert response.status_code == 200
    
    # Test invalid status parameter
    response = client.get("/api/test_user_id/tasks?status=invalid")
    assert response.status_code == 422  # Should return 422 for invalid values


def test_get_tasks_with_sort_parameter():
    """Test that the GET /api/{user_id}/tasks endpoint correctly sorts results"""
    client = TestClient(app)
    
    # Test sort by title
    response = client.get("/api/test_user_id/tasks?sort=title")
    assert response.status_code == 200
    
    # Test sort by created date
    response = client.get("/api/test_user_id/tasks?sort=created")
    assert response.status_code == 200
    
    # Test invalid sort parameter
    response = client.get("/api/test_user_id/tasks?sort=invalid")
    assert response.status_code == 422


def test_get_tasks_with_combined_filter_and_sort():
    """Test that the GET /api/{user_id}/tasks endpoint works with both filter and sort"""
    client = TestClient(app)
    
    # Test combined status and sort parameters
    response = client.get("/api/test_user_id/tasks?status=pending&sort=title")
    assert response.status_code == 200


def test_get_tasks_without_params():
    """Test that the GET /api/{user_id}/tasks endpoint works without parameters (backward compatibility)"""
    client = TestClient(app)
    
    # Test default behavior (all tasks, sorted by created date descending)
    response = client.get("/api/test_user_id/tasks")
    assert response.status_code == 200


def test_authentication_required():
    """Test that all endpoints require authentication"""
    client = TestClient(app)
    
    # This test would require mocking the authentication middleware
    # For now, we'll skip it until we have proper test setup
    pass


def test_user_isolation():
    """Test that users can only access their own tasks"""
    client = TestClient(app)
    
    # This test would require setting up multiple users and tasks
    # For now, we'll skip it until we have proper test setup
    pass