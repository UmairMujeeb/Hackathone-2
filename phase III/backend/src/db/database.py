from sqlmodel import create_engine, Session
from sqlmodel import SQLModel
import os
from dotenv import load_dotenv
from contextlib import contextmanager
from fastapi import Depends

load_dotenv()

# Database setup
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_test.db")  # Using SQLite for testing
engine = create_engine(DATABASE_URL, echo=True)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


from fastapi import Depends
from typing import Generator

def get_session() -> Generator[Session, None, None]:
    """FastAPI dependency to get database session."""
    with Session(engine) as session:
        try:
            yield session
        finally:
            session.close()