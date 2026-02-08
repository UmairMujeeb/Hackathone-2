#!/usr/bin/env python3
"""
Simple script to run the Todo application.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo_app.main import main

if __name__ == "__main__":
    main()