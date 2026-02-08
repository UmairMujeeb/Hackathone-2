#!/usr/bin/env python3
"""
Debug server to catch the actual exception
"""
import sys
import os
import traceback
import logging

# Set up logging to show errors
logging.basicConfig(level=logging.DEBUG)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import app
from fastapi import Request
from fastapi.responses import JSONResponse
import uvicorn

# Add exception handler middleware
@app.middleware("http")
async def log_exceptions(request: Request, call_next):
    try:
        response = await call_next(request)
    except Exception as e:
        print(f"EXCEPTION IN REQUEST: {request.method} {request.url}")
        print(f"EXCEPTION TYPE: {type(e).__name__}")
        print(f"EXCEPTION MESSAGE: {str(e)}")
        print("FULL TRACEBACK:")
        traceback.print_exc()
        print("--- END EXCEPTION ---")

        # Return error response
        return JSONResponse(
            status_code=500,
            content={"detail": f"Internal Server Error: {str(e)}"}
        )
    return response

if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=False,  # Disable reload to see actual errors
        log_level="debug"
    )