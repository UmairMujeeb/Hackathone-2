"""
Migration script for adding due_date column to the tasks table
"""

from sqlalchemy import create_engine, inspect
from sqlalchemy.sql import text
import os

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_local.db")

def run_migration():
    engine = create_engine(DATABASE_URL)

    # Check if due_date column already exists
    inspector = inspect(engine)
    columns = [col['name'] for col in inspector.get_columns('task')]

    if 'due_date' not in columns:
        # Add due_date column to the task table using a safe approach for SQLite
        with engine.connect() as conn:
            # Recreate the table with the new column (SQLite-safe approach)
            # First, create the new table with due_date column
            conn.execute(text("""
                CREATE TABLE task_new (
                    title VARCHAR(200) NOT NULL,
                    description VARCHAR(1000),
                    completed BOOLEAN NOT NULL,
                    user_id VARCHAR NOT NULL,
                    id INTEGER NOT NULL PRIMARY KEY,
                    created_at DATETIME,
                    updated_at DATETIME,
                    due_date DATETIME
                )
            """))

            # Copy data from old table to new table
            conn.execute(text("""
                INSERT INTO task_new (title, description, completed, user_id, id, created_at, updated_at)
                SELECT title, description, completed, user_id, id, created_at, updated_at
                FROM task
            """))

            # Drop the old table
            conn.execute(text("DROP TABLE task"))

            # Rename the new table to the original name
            conn.execute(text("ALTER TABLE task_new RENAME TO task"))

            conn.commit()
        print("Due date column added to tasks table successfully!")
    else:
        print("Due date column already exists in tasks table.")

if __name__ == "__main__":
    run_migration()