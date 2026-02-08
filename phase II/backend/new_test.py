#!/usr/bin/env python3
"""
New test script to debug the registration issue with a fresh email
"""
import sys
import os
import uuid
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import app
from fastapi.testclient import TestClient

def test_registration_fresh():
    client = TestClient(app, raise_server_exceptions=False)

    # Generate a unique email
    unique_email = f"test_{uuid.uuid4()}@example.com"

    response = client.post(
        "/api/auth/register",
        json={
            "email": unique_email,
            "password": "testpass123",
            "name": "Fresh Test User"
        }
    )

    print(f"Unique email: {unique_email}")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")

    if response.status_code == 200:
        print("SUCCESS: Registration worked!")
    elif response.status_code == 500:
        print("ERROR: Registration failed with 500")
    else:
        print(f"OTHER: Registration returned {response.status_code}")

if __name__ == "__main__":
    test_registration_fresh()