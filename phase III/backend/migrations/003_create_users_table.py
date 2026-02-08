"""Migration to create users table"""

from sqlmodel import Session, select
from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import table, column
from datetime import datetime

# Define the table structure for the migration
users_table = table('user',
    column('id', sa.VARCHAR(255)),
    column('email', sa.VARCHAR(255)),
    column('name', sa.VARCHAR(255)),
    column('hashed_password', sa.TEXT),
    column('created_at', sa.DateTime),
    column('updated_at', sa.DateTime),
)


def upgrade():
    # Create users table
    op.create_table('user',
        sa.Column('id', sa.VARCHAR(255), primary_key=True),
        sa.Column('email', sa.VARCHAR(255), nullable=False, unique=True),
        sa.Column('name', sa.VARCHAR(255), nullable=True),
        sa.Column('hashed_password', sa.TEXT, nullable=False),
        sa.Column('created_at', sa.DateTime, server_default=sa.func.now()),
        sa.Column('updated_at', sa.DateTime, server_default=sa.func.now(), onupdate=sa.func.now()),
        sa.Index('ix_user_email', 'email', unique=True)
    )


def downgrade():
    # Drop users table
    op.drop_table('user')