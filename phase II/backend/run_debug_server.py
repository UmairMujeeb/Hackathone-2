#!/usr/bin/env python3
"""
Run the server with full exception traceback
"""
import sys
import os
import traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import the app
from main import app
import uvicorn

if __name__ == "__main__":
    try:
        uvicorn.run(
            app,
            host="0.0.0.0",
            port=8000,
            reload=True,
            log_level="debug"
        )
    except Exception as e:
        print("Error starting server:")
        traceback.print_exc()
        sys.exit(1)