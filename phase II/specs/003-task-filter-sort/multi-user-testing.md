# Multi-User Testing: User Isolation Verification

## Objective
Verify that the task filtering and sorting functionality maintains complete user isolation, ensuring that users can only access their own tasks regardless of filter or sort parameters applied.

## Test Scenarios

### Test 1: Cross-User Access Prevention with Filters
**Scenario**: User A attempts to access User B's tasks using filter parameters

**Steps**:
1. Create two users: User A and User B
2. User A creates 3-5 tasks (mix of pending and completed)
3. User B creates 3-5 tasks (mix of pending and completed)
4. User A logs in and notes their user_id
5. Using User A's JWT token, attempt to access User B's tasks via API:
   - `GET /api/{user_b_id}/tasks?status=all`
   - `GET /api/{user_b_id}/tasks?status=pending`
   - `GET /api/{user_b_id}/tasks?status=completed`
   - `GET /api/{user_b_id}/tasks?sort=title`
   - `GET /api/{user_b_id}/tasks?status=pending&sort=created`

**Expected Result**: All requests return 403 Forbidden or 404 Not Found, with no access to User B's tasks.

### Test 2: Cross-User Access Prevention with Sort Parameters
**Scenario**: User A attempts to access User B's tasks using sort parameters

**Steps**:
1. Using User A's JWT token, attempt to access User B's tasks with different sort options:
   - `GET /api/{user_b_id}/tasks?sort=created`
   - `GET /api/{user_b_id}/tasks?sort=title`
   - `GET /api/{user_b_id}/tasks?sort=created_asc`
   - `GET /api/{user_b_id}/tasks?sort=title_desc`

**Expected Result**: All requests return 403 Forbidden or 404 Not Found, with no access to User B's tasks.

### Test 3: Combined Filter and Sort Isolation
**Scenario**: User A attempts to access User B's tasks using combined filter and sort parameters

**Steps**:
1. Using User A's JWT token, attempt to access User B's tasks with combined parameters:
   - `GET /api/{user_b_id}/tasks?status=pending&sort=title`
   - `GET /api/{user_b_id}/tasks?status=completed&sort=created`
   - `GET /api/{user_b_id}/tasks?status=pending&sort=created_asc`
   - `GET /api/{user_b_id}/tasks?status=completed&sort=title_desc`

**Expected Result**: All requests return 403 Forbidden or 404 Not Found, with no access to User B's tasks.

### Test 4: User A's Own Tasks with Filters and Sorts
**Scenario**: Verify that User A can properly filter and sort their own tasks

**Steps**:
1. User A logs in with their JWT token
2. Apply various filter and sort combinations to their own tasks:
   - `GET /api/{user_a_id}/tasks?status=all`
   - `GET /api/{user_a_id}/tasks?status=pending`
   - `GET /api/{user_a_id}/tasks?status=completed`
   - `GET /api/{user_a_id}/tasks?sort=title`
   - `GET /api/{user_a_id}/tasks?sort=created`
   - `GET /api/{user_a_id}/tasks?status=pending&sort=title`
   - `GET /api/{user_a_id}/tasks?status=completed&sort=created`

**Expected Result**: All requests return 200 OK with User A's tasks properly filtered and sorted according to parameters.

### Test 5: User B's Own Tasks with Filters and Sorts
**Scenario**: Verify that User B can properly filter and sort their own tasks

**Steps**:
1. User B logs in with their JWT token
2. Apply various filter and sort combinations to their own tasks:
   - `GET /api/{user_b_id}/tasks?status=all`
   - `GET /api/{user_b_id}/tasks?status=pending`
   - `GET /api/{user_b_id}/tasks?status=completed`
   - `GET /api/{user_b_id}/tasks?sort=title`
   - `GET /api/{user_b_id}/tasks?sort=created`
   - `GET /api/{user_b_id}/tasks?status=pending&sort=title`
   - `GET /api/{user_b_id}/tasks?status=completed&sort=created`

**Expected Result**: All requests return 200 OK with User B's tasks properly filtered and sorted according to parameters.

### Test 6: Edge Case - Invalid User ID
**Scenario**: Attempt to access tasks with an invalid or non-existent user ID

**Steps**:
1. Using a valid JWT token from User A
2. Attempt to access tasks with an invalid user ID in the path:
   - `GET /api/invalid-user-id/tasks?status=pending&sort=title`

**Expected Result**: Return 403 Forbidden or 404 Not Found, with no information leaked about whether the user exists.

### Test 7: Edge Case - Tampering with JWT User ID
**Scenario**: Verify that changing the user_id in the JWT payload doesn't bypass security

**Steps**:
1. This would require creating a modified JWT token with a different user_id
2. Attempt to access tasks with the tampered token
3. Verify that the system validates the token properly and enforces the original authenticated user's permissions

**Expected Result**: Requests with tampered JWT tokens should return 401 Unauthorized or 403 Forbidden.

## Automated Test Implementation

```python
import pytest
from fastapi.testclient import TestClient
from backend.src.main import app
from backend.src.models.task import Task
from unittest.mock import patch, MagicMock

@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client

def test_cross_user_access_prevention_with_filters(client):
    """Test that users cannot access other users' tasks even with filter parameters"""
    with patch('backend.src.dependencies.auth.get_current_user') as mock_auth:
        # Authenticate as User A
        mock_auth.return_value = {"user_id": "user_a_123"}
        
        with patch('sqlmodel.Session') as mock_session_class:
            mock_session = MagicMock()
            mock_session_class.return_value.__enter__.return_value = mock_session
            
            with patch('backend.src.api.tasks.task_service') as mock_task_service:
                # Try to access User B's tasks with status filter
                response = client.get("/api/user_b_456/tasks?status=pending")
                
                # Should return 403 Forbidden (not 404 to avoid user enumeration)
                assert response.status_code in [403, 404]
                
                # Verify that the task service was never called with user_b_456's tasks
                mock_task_service.get_filtered_sorted_tasks.assert_not_called()

def test_cross_user_access_prevention_with_sort(client):
    """Test that users cannot access other users' tasks even with sort parameters"""
    with patch('backend.src.dependencies.auth.get_current_user') as mock_auth:
        # Authenticate as User A
        mock_auth.return_value = {"user_id": "user_a_123"}
        
        with patch('sqlmodel.Session') as mock_session_class:
            mock_session = MagicMock()
            mock_session_class.return_value.__enter__.return_value = mock_session
            
            with patch('backend.src.api.tasks.task_service') as mock_task_service:
                # Try to access User B's tasks with sort parameter
                response = client.get("/api/user_b_456/tasks?sort=title")
                
                # Should return 403 Forbidden (not 404 to avoid user enumeration)
                assert response.status_code in [403, 404]
                
                # Verify that the task service was never called with user_b_456's tasks
                mock_task_service.get_filtered_sorted_tasks.assert_not_called()
```

## Success Criteria

- [ ] All cross-user access attempts return 403 or 404 (no data leakage)
- [ ] Each user can properly filter and sort their own tasks
- [ ] Combined filter and sort operations work correctly for each user
- [ ] No performance degradation when applying filters and sorts
- [ ] Error responses don't reveal information about other users' existence