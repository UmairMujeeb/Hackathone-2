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


def test_get_tasks_with_status_all(client):
    """Test that GET /api/{user_id}/tasks with status=all returns all tasks for the user"""
    with patch('backend.src.dependencies.auth.get_current_user') as mock_auth:
        mock_auth.return_value = {"user_id": "test_user_123"}
        
        # Mock the database session
        with patch('sqlmodel.Session') as mock_session_class:
            mock_session = MagicMock()
            mock_session_class.return_value.__enter__.return_value = mock_session
            
            # Mock the task service
            with patch('backend.src.api.tasks.task_service') as mock_task_service:
                mock_tasks = [
                    Task(id=1, title="Task 1", completed=False, user_id="test_user_123"),
                    Task(id=2, title="Task 2", completed=True, user_id="test_user_123")
                ]
                mock_task_service.get_filtered_sorted_tasks.return_value = mock_tasks
                
                response = client.get("/api/test_user_123/tasks?status=all")
                
                assert response.status_code == 200
                data = response.json()
                assert len(data) == 2
                mock_task_service.get_filtered_sorted_tasks.assert_called_once_with(
                    user_id="test_user_123",
                    status_filter="all",
                    sort_option=None,
                    db_session=mock_session
                )


def test_get_tasks_with_status_pending(client):
    """Test that GET /api/{user_id}/tasks with status=pending returns only pending tasks"""
    with patch('backend.src.dependencies.auth.get_current_user') as mock_auth:
        mock_auth.return_value = {"user_id": "test_user_123"}
        
        # Mock the database session
        with patch('sqlmodel.Session') as mock_session_class:
            mock_session = MagicMock()
            mock_session_class.return_value.__enter__.return_value = mock_session
            
            # Mock the task service
            with patch('backend.src.api.tasks.task_service') as mock_task_service:
                mock_tasks = [
                    Task(id=1, title="Pending Task", completed=False, user_id="test_user_123")
                ]
                mock_task_service.get_filtered_sorted_tasks.return_value = mock_tasks
                
                response = client.get("/api/test_user_123/tasks?status=pending")
                
                assert response.status_code == 200
                data = response.json()
                assert len(data) == 1
                assert data[0]["completed"] is False
                mock_task_service.get_filtered_sorted_tasks.assert_called_once_with(
                    user_id="test_user_123",
                    status_filter="pending",
                    sort_option=None,
                    db_session=mock_session
                )


def test_get_tasks_with_status_completed(client):
    """Test that GET /api/{user_id}/tasks with status=completed returns only completed tasks"""
    with patch('backend.src.dependencies.auth.get_current_user') as mock_auth:
        mock_auth.return_value = {"user_id": "test_user_123"}
        
        # Mock the database session
        with patch('sqlmodel.Session') as mock_session_class:
            mock_session = MagicMock()
            mock_session_class.return_value.__enter__.return_value = mock_session
            
            # Mock the task service
            with patch('backend.src.api.tasks.task_service') as mock_task_service:
                mock_tasks = [
                    Task(id=2, title="Completed Task", completed=True, user_id="test_user_123")
                ]
                mock_task_service.get_filtered_sorted_tasks.return_value = mock_tasks
                
                response = client.get("/api/test_user_123/tasks?status=completed")
                
                assert response.status_code == 200
                data = response.json()
                assert len(data) == 1
                assert data[0]["completed"] is True
                mock_task_service.get_filtered_sorted_tasks.assert_called_once_with(
                    user_id="test_user_123",
                    status_filter="completed",
                    sort_option=None,
                    db_session=mock_session
                )


def test_get_tasks_without_status_param_defaults_to_all(client):
    """Test that GET /api/{user_id}/tasks without status param returns all tasks (default behavior)"""
    with patch('backend.src.dependencies.auth.get_current_user') as mock_auth:
        mock_auth.return_value = {"user_id": "test_user_123"}
        
        # Mock the database session
        with patch('sqlmodel.Session') as mock_session_class:
            mock_session = MagicMock()
            mock_session_class.return_value.__enter__.return_value = mock_session
            
            # Mock the task service
            with patch('backend.src.api.tasks.task_service') as mock_task_service:
                mock_tasks = [
                    Task(id=1, title="Task 1", completed=False, user_id="test_user_123"),
                    Task(id=2, title="Task 2", completed=True, user_id="test_user_123")
                ]
                mock_task_service.get_filtered_sorted_tasks.return_value = mock_tasks
                
                response = client.get("/api/test_user_123/tasks")
                
                assert response.status_code == 200
                data = response.json()
                assert len(data) == 2
                mock_task_service.get_filtered_sorted_tasks.assert_called_once_with(
                    user_id="test_user_123",
                    status_filter=None,
                    sort_option=None,
                    db_session=mock_session
                )