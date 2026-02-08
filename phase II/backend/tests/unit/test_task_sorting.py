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


def test_get_tasks_with_sort_created(client):
    """Test that GET /api/{user_id}/tasks with sort=created returns tasks sorted by creation date (newest first)"""
    with patch('backend.src.dependencies.auth.get_current_user') as mock_auth:
        mock_auth.return_value = {"user_id": "test_user_123"}
        
        # Mock the database session
        with patch('sqlmodel.Session') as mock_session_class:
            mock_session = MagicMock()
            mock_session_class.return_value.__enter__.return_value = mock_session
            
            # Mock the task service
            with patch('backend.src.api.tasks.task_service') as mock_task_service:
                # Create mock tasks with different creation dates
                mock_tasks = [
                    Task(id=3, title="Latest Task", completed=False, user_id="test_user_123", created_at="2026-01-20T12:00:00Z"),
                    Task(id=1, title="Older Task", completed=False, user_id="test_user_123", created_at="2026-01-20T10:00:00Z"),
                    Task(id=2, title="Recent Task", completed=True, user_id="test_user_123", created_at="2026-01-20T11:00:00Z")
                ]
                mock_task_service.get_filtered_sorted_tasks.return_value = mock_tasks
                
                response = client.get("/api/test_user_123/tasks?sort=created")
                
                assert response.status_code == 200
                data = response.json()
                assert len(data) == 3
                # Verify the order is newest first (by created_at)
                assert data[0]["id"] == 3  # Latest Task
                assert data[1]["id"] == 2  # Recent Task
                assert data[2]["id"] == 1  # Older Task
                mock_task_service.get_filtered_sorted_tasks.assert_called_once_with(
                    user_id="test_user_123",
                    status_filter=None,
                    sort_option="created",
                    db_session=mock_session
                )


def test_get_tasks_with_sort_title(client):
    """Test that GET /api/{user_id}/tasks with sort=title returns tasks sorted alphabetically by title (A-Z)"""
    with patch('backend.src.dependencies.auth.get_current_user') as mock_auth:
        mock_auth.return_value = {"user_id": "test_user_123"}
        
        # Mock the database session
        with patch('sqlmodel.Session') as mock_session_class:
            mock_session = MagicMock()
            mock_session_class.return_value.__enter__.return_value = mock_session
            
            # Mock the task service
            with patch('backend.src.api.tasks.task_service') as mock_task_service:
                # Create mock tasks with different titles
                mock_tasks = [
                    Task(id=2, title="Zebra Task", completed=False, user_id="test_user_123"),
                    Task(id=1, title="Alpha Task", completed=True, user_id="test_user_123"),
                    Task(id=3, title="Middle Task", completed=False, user_id="test_user_123")
                ]
                mock_task_service.get_filtered_sorted_tasks.return_value = mock_tasks
                
                response = client.get("/api/test_user_123/tasks?sort=title")
                
                assert response.status_code == 200
                data = response.json()
                assert len(data) == 3
                # Verify the order is alphabetical (A-Z)
                assert data[0]["id"] == 1  # Alpha Task
                assert data[1]["id"] == 3  # Middle Task
                assert data[2]["id"] == 2  # Zebra Task
                mock_task_service.get_filtered_sorted_tasks.assert_called_once_with(
                    user_id="test_user_123",
                    status_filter=None,
                    sort_option="title",
                    db_session=mock_session
                )


def test_get_tasks_with_sort_created_asc(client):
    """Test that GET /api/{user_id}/tasks with sort=created_asc returns tasks sorted by creation date (oldest first)"""
    with patch('backend.src.dependencies.auth.get_current_user') as mock_auth:
        mock_auth.return_value = {"user_id": "test_user_123"}
        
        # Mock the database session
        with patch('sqlmodel.Session') as mock_session_class:
            mock_session = MagicMock()
            mock_session_class.return_value.__enter__.return_value = mock_session
            
            # Mock the task service
            with patch('backend.src.api.tasks.task_service') as mock_task_service:
                # Create mock tasks with different creation dates
                mock_tasks = [
                    Task(id=3, title="Latest Task", completed=False, user_id="test_user_123", created_at="2026-01-20T12:00:00Z"),
                    Task(id=1, title="Older Task", completed=False, user_id="test_user_123", created_at="2026-01-20T10:00:00Z"),
                    Task(id=2, title="Recent Task", completed=True, user_id="test_user_123", created_at="2026-01-20T11:00:00Z")
                ]
                mock_task_service.get_filtered_sorted_tasks.return_value = mock_tasks
                
                response = client.get("/api/test_user_123/tasks?sort=created_asc")
                
                assert response.status_code == 200
                data = response.json()
                assert len(data) == 3
                # Verify the order is oldest first (ascending by created_at)
                assert data[0]["id"] == 1  # Older Task
                assert data[1]["id"] == 2  # Recent Task
                assert data[2]["id"] == 3  # Latest Task
                mock_task_service.get_filtered_sorted_tasks.assert_called_once_with(
                    user_id="test_user_123",
                    status_filter=None,
                    sort_option="created_asc",
                    db_session=mock_session
                )


def test_get_tasks_with_sort_title_desc(client):
    """Test that GET /api/{user_id}/tasks with sort=title_desc returns tasks sorted alphabetically by title (Z-A)"""
    with patch('backend.src.dependencies.auth.get_current_user') as mock_auth:
        mock_auth.return_value = {"user_id": "test_user_123"}
        
        # Mock the database session
        with patch('sqlmodel.Session') as mock_session_class:
            mock_session = MagicMock()
            mock_session_class.return_value.__enter__.return_value = mock_session
            
            # Mock the task service
            with patch('backend.src.api.tasks.task_service') as mock_task_service:
                # Create mock tasks with different titles
                mock_tasks = [
                    Task(id=1, title="Alpha Task", completed=True, user_id="test_user_123"),
                    Task(id=3, title="Middle Task", completed=False, user_id="test_user_123"),
                    Task(id=2, title="Zebra Task", completed=False, user_id="test_user_123")
                ]
                mock_task_service.get_filtered_sorted_tasks.return_value = mock_tasks
                
                response = client.get("/api/test_user_123/tasks?sort=title_desc")
                
                assert response.status_code == 200
                data = response.json()
                assert len(data) == 3
                # Verify the order is reverse alphabetical (Z-A)
                assert data[0]["id"] == 2  # Zebra Task
                assert data[1]["id"] == 3  # Middle Task
                assert data[2]["id"] == 1  # Alpha Task
                mock_task_service.get_filtered_sorted_tasks.assert_called_once_with(
                    user_id="test_user_123",
                    status_filter=None,
                    sort_option="title_desc",
                    db_session=mock_session
                )