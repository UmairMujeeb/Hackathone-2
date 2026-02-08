#!/usr/bin/env python3
"""
Debug script to test the auth functionality and identify the error
"""

import asyncio
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from src.api import auth
from src.db.database import get_session
from sqlmodel import Session
from unittest.mock import MagicMock

# Create a simple app with just the auth routes for testing
app = FastAPI()
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])

def test_registration():
    """Test registration functionality directly"""
    client = TestClient(app)

    # Try registering a user
    response = client.post(
        "/api/auth/register",
        json={
            "email": "debug@example.com",
            "password": "debugpass123"
        },
        headers={"Content-Type": "application/json"}
    )

    print(f"Status Code: {response.status_code}")
    print(f"Response Text: {response.text}")
    print(f"Response Headers: {response.headers}")

    if response.status_code != 200:
        print("\nTrying to get more details by enabling exception propagation...")
        # Enable debug mode to see full traceback
        import logging
        logging.basicConfig(level=logging.DEBUG)

        # Try again with exception handling
        try:
            response = client.post(
                "/api/auth/register",
                json={
                    "email": "debug2@example.com",
                    "password": "debugpass123"
                }
            )
            print(f"Second attempt - Status: {response.status_code}, Response: {response.text}")
        except Exception as e:
            print(f"Exception occurred: {e}")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    test_registration()