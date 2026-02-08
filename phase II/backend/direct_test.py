#!/usr/bin/env python3
"""
Direct test of the registration function
"""
import sys
import os
import traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.api.auth import register_user, UserRegistrationRequest
from src.db.database import get_session
from sqlmodel import Session

def test_register_function_directly():
    """Test the register function directly"""
    try:
        # Get session manually using the generator
        gen = get_session()
        session = next(gen)

        try:
            # Create test request
            request = UserRegistrationRequest(
                email="direct_test@example.com",
                password="testpass123",
                name="Direct Test User"
            )

            print("Calling register_user function...")
            result = register_user(request, session)
            print(f"Success! Result: {result}")
            print(f"Result type: {type(result)}")
            print(f"Result attributes: {dir(result) if hasattr(result, '__dict__') else 'No __dict__'}")

            # Try to serialize to dict
            if hasattr(result, 'dict'):
                result_dict = result.dict()
                print(f"Serialized to dict: {result_dict}")
            elif hasattr(result, '__dict__'):
                result_dict = result.__dict__
                print(f"Converted to dict: {result_dict}")

        except Exception as e:
            print(f"Error in register_user function: {e}")
            print("Full traceback:")
            traceback.print_exc()
        finally:
            # Close the generator properly
            try:
                next(gen)
            except StopIteration:
                pass
    except Exception as e:
        print(f"Error setting up test: {e}")
        traceback.print_exc()

if __name__ == "__main__":
    test_register_function_directly()