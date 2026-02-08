import pytest
from fastapi.testclient import TestClient
from backend.src.main import app
from backend.src.models.task import Task
from backend.src.services.task_service import TaskService
from sqlmodel import create_engine, Session, SQLModel
from backend.src.main import engine
from unittest.mock import patch, MagicMock


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_get_tasks_with_combined_filter_and_sort(client):
    """Test that GET /api/{user_id}/tasks works with both status filter and sort parameters combined"""
    with patch('backend.src.dependencies.auth.get_current_user') as mock_auth:
        mock_auth.return_value = {"user_id": "test_user_123"}
        
        # Mock the database session
        with patch('sqlmodel.Session') as mock_session_class:
            mock_session = MagicMock()
            mock_session_class.return_value.__enter__.return_value = mock_session
            
            # Mock the task service
            with patch('backend.src.api.tasks.task_service') as mock_task_service:
                # Create mock tasks with different statuses and titles
                mock_tasks = [
                    Task(id=3, title="Z Task", completed=False, user_id="test_user_123"),
                    Task(id=1, title="A Task", completed=False, user_id="test_user_123"),
                    Task(id=2, title="M Task", completed=False, user_id="test_user_123")
                ]
                mock_task_service.get_filtered_sorted_tasks.return_value = mock_tasks
                
                # Test: status=pending + sort=title (should return pending tasks sorted by title A-Z)
                response = client.get("/api/test_user_123/tasks?status=pending&sort=title")
                
                assert response.status_code == 200
                data = response.json()
                assert len(data) == 3
                # Verify only pending tasks are returned (completed=False)
                for task in data:
                    assert task["completed"] is False
                # Verify they are sorted by title A-Z
                assert data[0]["title"] == "A Task"
                assert data[1]["title"] == "M Task"
                assert data[2]["title"] == "Z Task"
                
                mock_task_service.get_filtered_sorted_tasks.assert_called_once_with(
                    user_id="test_user_123",
                    status_filter="pending",
                    sort_option="title",
                    db_session=mock_session
                )


def test_get_tasks_combined_completed_and_newest_first(client):
    """Test that GET /api/{user_id}/tasks with status=completed and sort=created returns completed tasks newest first"""
    with patch('backend.src.dependencies.auth.get_current_user') as mock_auth:
        mock_auth.return_value = {"user_id": "test_user_123"}
        
        # Mock the database session
        with patch('sqlmodel.Session') as mock_session_class:
            mock_session = MagicMock()
            mock_session_class.return_value.__enter__.return_value = mock_session
            
            # Mock the task service
            with patch('backend.src.api.tasks.task_service') as mock_task_service:
                # Create mock completed tasks with different creation dates
                mock_tasks = [
                    Task(id=3, title="Latest Completed", completed=True, user_id="test_user_123", created_at="2026-01-20T12:00:00Z"),
                    Task(id=1, title="Oldest Completed", completed=True, user_id="test_user_123", created_at="2026-01-20T10:00:00Z"),
                    Task(id=2, title="Recent Completed", completed=True, user_id="test_user_123", created_at="2026-01-20T11:00:00Z")
                ]
                mock_task_service.get_filtered_sorted_tasks.return_value = mock_tasks
                
                # Test: status=completed + sort=created (should return completed tasks sorted by creation date, newest first)
                response = client.get("/api/test_user_123/tasks?status=completed&sort=created")
                
                assert response.status_code == 200
                data = response.json()
                assert len(data) == 3
                # Verify only completed tasks are returned (completed=True)
                for task in data:
                    assert task["completed"] is True
                # Verify they are sorted by creation date, newest first
                assert data[0]["id"] == 3  # Latest Completed
                assert data[1]["id"] == 2  # Recent Completed
                assert data[2]["id"] == 1  # Oldest Completed
                
                mock_task_service.get_filtered_sorted_tasks.assert_called_once_with(
                    user_id="test_user_123",
                    status_filter="completed",
                    sort_option="created",
                    db_session=mock_session
                )


def test_get_tasks_combined_pending_and_oldest_first(client):
    """Test that GET /api/{user_id}/tasks with status=pending and sort=created_asc returns pending tasks oldest first"""
    with patch('backend.src.dependencies.auth.get_current_user') as mock_auth:
        mock_auth.return_value = {"user_id": "test_user_123"}
        
        # Mock the database session
        with patch('sqlmodel.Session') as mock_session_class:
            mock_session = MagicMock()
            mock_session_class.return_value.__enter__.return_value = mock_session
            
            # Mock the task service
            with patch('backend.src.api.tasks.task_service') as mock_task_service:
                # Create mock pending tasks with different creation dates
                mock_tasks = [
                    Task(id=3, title="Latest Pending", completed=False, user_id="test_user_123", created_at="2026-01-20T12:00:00Z"),
                    Task(id=1, title="Oldest Pending", completed=False, user_id="test_user_123", created_at="2026-01-20T10:00:00Z"),
                    Task(id=2, title="Recent Pending", completed=False, user_id="test_user_123", created_at="2026-01-20T11:00:00Z")
                ]
                mock_task_service.get_filtered_sorted_tasks.return_value = mock_tasks
                
                # Test: status=pending + sort=created_asc (should return pending tasks sorted by creation date, oldest first)
                response = client.get("/api/test_user_123/tasks?status=pending&sort=created_asc")
                
                assert response.status_code == 200
                data = response.json()
                assert len(data) == 3
                # Verify only pending tasks are returned (completed=False)
                for task in data:
                    assert task["completed"] is False
                # Verify they are sorted by creation date, oldest first
                assert data[0]["id"] == 1  # Oldest Pending
                assert data[1]["id"] == 2  # Recent Pending
                assert data[2]["id"] == 3  # Latest Pending
                
                mock_task_service.get_filtered_sorted_tasks.assert_called_once_with(
                    user_id="test_user_123",
                    status_filter="pending",
                    sort_option="created_asc",
                    db_session=mock_session
                )


def test_get_tasks_combined_all_params_no_change(client):
    """Test that GET /api/{user_id}/tasks with status=all and default sort returns all tasks in default order"""
    with patch('backend.src.dependencies.auth.get_current_user') as mock_auth:
        mock_auth.return_value = {"user_id": "test_user_123"}
        
        # Mock the database session
        with patch('sqlmodel.Session') as mock_session_class:
            mock_session = MagicMock()
            mock_session_class.return_value.__enter__.return_value = mock_session
            
            # Mock the task service
            with patch('backend.src.api.tasks.task_service') as mock_task_service:
                # Create mock tasks with different statuses
                mock_tasks = [
                    Task(id=4, title="Latest Completed", completed=True, user_id="test_user_123", created_at="2026-01-20T13:00:00Z"),
                    Task(id=1, title="Oldest Pending", completed=False, user_id="test_user_123", created_at="2026-01-20T10:00:00Z"),
                    Task(id=3, title="Recent Completed", completed=True, user_id="test_user_123", created_at="2026-01-20T12:00:00Z"),
                    Task(id=2, title="Recent Pending", completed=False, user_id="test_user_123", created_at="2026-01-20T11:00:00Z")
                ]
                mock_task_service.get_filtered_sorted_tasks.return_value = mock_tasks
                
                # Test: status=all + default sort (should return all tasks in default order)
                response = client.get("/api/test_user_123/tasks?status=all")
                
                assert response.status_code == 200
                data = response.json()
                assert len(data) == 4  # All tasks should be returned
                
                mock_task_service.get_filtered_sorted_tasks.assert_called_once_with(
                    user_id="test_user_123",
                    status_filter="all",
                    sort_option=None,
                    db_session=mock_session
                )