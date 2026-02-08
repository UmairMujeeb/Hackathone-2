"""
Test script to verify the registration endpoint works correctly
"""
import requests
import json

# Test the registration endpoint
BASE_URL = "http://localhost:8000"

def test_registration():
    url = f"{BASE_URL}/api/auth/register"
    
    # Sample registration data
    registration_data = {
        "email": "testuser@example.com",
        "password": "securepassword123",
        "name": "Test User"
    }
    
    try:
        print("Sending registration request...")
        response = requests.post(url, json=registration_data)
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ Registration successful!")
            return True
        else:
            print("❌ Registration failed!")
            return False
            
    except Exception as e:
        print(f"❌ Error during registration: {e}")
        return False

if __name__ == "__main__":
    test_registration()