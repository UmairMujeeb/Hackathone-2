#!/usr/bin/env python3
"""
Debug script to test the registration endpoint and catch the actual error
"""

import sys
import os
import traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import app
from fastapi.testclient import TestClient

def test_registration_with_detailed_error():
    """Test registration with detailed error catching"""
    client = TestClient(app, raise_server_exceptions=False)

    print("Testing registration endpoint...")
    response = client.post(
        "/api/auth/register",
        json={
            "email": "debug@example.com",
            "password": "testpass123",
            "name": "Debug User"
        }
    )

    print(f"Response Status: {response.status_code}")
    print(f"Response Text: {response.text}")

    if response.status_code == 500:
        print("\n--- SERVER ERROR DETAILS ---")

        # Try to get the exception if available
        try:
            import io
            from contextlib import redirect_stderr

            # Test with direct function call to see the actual error
            from src.api.auth import register_user
            from src.models.user import UserRegistrationRequest
            from src.db.database import get_session
            from sqlmodel import Session

            # Create a test session
            from contextlib import next as next_gen
            gen = get_session()
            session = next(gen)

            try:
                request = UserRegistrationRequest(email="debug_func@example.com", password="test123", name="Debug Func")
                result = register_user(request, session)
                print(f"Direct function call result: {result}")
            except Exception as e:
                print(f"Direct function call error: {e}")
                traceback.print_exc()
            finally:
                try:
                    next(gen)  # Close the generator
                except StopIteration:
                    pass
        except Exception as e:
            print(f"Error during direct test: {e}")
            traceback.print_exc()

if __name__ == "__main__":
    test_registration_with_detailed_error()