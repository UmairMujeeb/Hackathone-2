#!/usr/bin/env python3
"""
Test script to debug the registration issue
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import app
from fastapi.testclient import TestClient

def test_registration_debug():
    client = TestClient(app, raise_server_exceptions=False)

    response = client.post(
        "/api/auth/register",
        json={
            "email": "debug@example.com",
            "password": "testpass123",
            "name": "Debug User"
        }
    )

    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")

    if response.status_code == 500:
        print("Testing with a simple GET request to see if server is working...")
        get_response = client.get("/")
        print(f"GET / Status: {get_response.status_code}")
        print(f"GET / Response: {get_response.text}")

if __name__ == "__main__":
    test_registration_debug()