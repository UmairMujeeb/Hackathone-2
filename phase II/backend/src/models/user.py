import uuid
from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
from sqlalchemy import Column, DateTime, func
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")


class UserBase(SQLModel):
    email: str = Field(unique=True, index=True)
    name: Optional[str] = None


class User(UserBase, table=True):
    __tablename__ = "user"  # Use consistent table name

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    hashed_password: str
    created_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime(timezone=True), server_default=func.now()))
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column=Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now()))


class UserRead(UserBase):
    id: str
    created_at: datetime
    updated_at: datetime


class UserCreate(UserBase):
    password: str


class UserUpdate(SQLModel):
    name: Optional[str] = None


def get_password_hash(password: str) -> str:
    # Truncate password to 72 bytes to comply with bcrypt limits
    password_bytes = password.encode('utf-8')
    if len(password_bytes) > 72:
        password_bytes = password_bytes[:72]
        # Ensure we don't cut in the middle of a multi-byte character
        try:
            password = password_bytes.decode('utf-8')
        except UnicodeDecodeError:
            # If cutting mid-character, try to decode safely
            password = password_bytes.decode('utf-8', errors='ignore')
    else:
        password = password_bytes.decode('utf-8')

    print(f"Password length before hash: {len(password.encode('utf-8'))} bytes")
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)