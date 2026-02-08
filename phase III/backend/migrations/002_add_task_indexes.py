"""
Database migration for task filtering and sorting indexes
This ensures efficient querying for the new filtering and sorting functionality
"""

from sqlalchemy import create_engine, text
from alembic import op
import os


def upgrade():
    """
    Add indexes to support efficient filtering and sorting operations
    """
    # Connect to the database
    bind = op.get_bind()
    
    # Add index for efficient filtering by user_id and completion status
    bind.execute(text("CREATE INDEX IF NOT EXISTS idx_tasks_user_id_completed ON tasks (user_id, completed);"))
    
    # Add index for efficient sorting by creation date
    bind.execute(text("CREATE INDEX IF NOT EXISTS idx_tasks_created_at ON tasks (created_at);"))
    
    # Add index for efficient sorting by title
    bind.execute(text("CREATE INDEX IF NOT EXISTS idx_tasks_title ON tasks (title);"))


def downgrade():
    """
    Remove the indexes added for filtering and sorting
    """
    # Connect to the database
    bind = op.get_bind()
    
    # Drop indexes
    bind.execute(text("DROP INDEX IF EXISTS idx_tasks_user_id_completed;"))
    bind.execute(text("DROP INDEX IF EXISTS idx_tasks_created_at;"))
    bind.execute(text("DROP INDEX IF EXISTS idx_tasks_title;"))