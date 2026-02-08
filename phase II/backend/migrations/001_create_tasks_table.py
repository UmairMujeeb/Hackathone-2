"""
Migration script for creating the tasks table
"""

from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
import os

# Import the Task model to create the table
from backend.src.models.task import Task

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_local.db")

def run_migration():
    engine = create_engine(DATABASE_URL)
    
    # Create all tables defined in the models
    Task.metadata.create_all(engine)
    print("Tasks table created successfully!")

if __name__ == "__main__":
    run_migration()