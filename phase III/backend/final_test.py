#!/usr/bin/env python3
"""
Final test to see if the direct session management fixed the issue
"""
import sys
import os
import uuid
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import app
from fastapi.testclient import TestClient

def final_test():
    client = TestClient(app, raise_server_exceptions=False)

    # Generate a unique email
    unique_email = f"final_{uuid.uuid4()}@example.com"

    print(f"Testing with unique email: {unique_email}")

    response = client.post(
        "/api/auth/register",
        json={
            "email": unique_email,
            "password": "testpass123",
            "name": "Final Test User"
        }
    )

    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")

    if response.status_code == 200:
        print("SUCCESS: Registration worked in TestClient!")
    elif response.status_code == 400:
        print("INFO: Email already exists (expected if tested before)")
    elif response.status_code == 500:
        print("ERROR: Registration failed with 500")
    else:
        print(f"OTHER: Registration returned {response.status_code}")

if __name__ == "__main__":
    final_test()