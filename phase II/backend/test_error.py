#!/usr/bin/env python3
"""
Direct test to identify the exact error
"""

import sys
import os
import traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the main app
from main import app
from fastapi.testclient import TestClient

# Enable detailed logging
import logging
logging.basicConfig(level=logging.DEBUG)

def test_direct():
    """Test directly with exception handling"""
    try:
        client = TestClient(app, raise_server_exceptions=False)

        print("Making registration request...")
        response = client.post(
            "/api/auth/register",
            json={
                "email": "error_test@example.com",
                "password": "testpass123"
            },
            headers={"Content-Type": "application/json"}
        )

        print(f"Status Code: {response.status_code}")
        print(f"Response Text: {response.text}")
        print(f"Response Reason: {response.reason_phrase}")

        if response.status_code == 500:
            print("\nServer Error Details:")
            print(response.text)

            # Try to get the original exception if possible
            if hasattr(response, 'exception') and response.exception:
                print(f"\nOriginal Exception: {response.exception}")
                traceback.print_exception(type(response.exception), response.exception, response.exception.__traceback__)

    except Exception as e:
        print(f"Outer exception occurred: {e}")
        traceback.print_exc()

if __name__ == "__main__":
    test_direct()