from fastapi import APIRouter, HTTPException, status, Depends
from pydantic import BaseModel
from pydantic import ConfigDict
from typing import Optional
from src.dependencies.auth import create_access_token
from datetime import datetime
import logging
from sqlmodel import Session, select
from src.db.database import get_session
from src.models.user import User, UserCreate, get_password_hash, verify_password

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()


class UserRegistrationRequest(BaseModel):
    email: str
    password: str
    name: Optional[str] = None


class UserLoginRequest(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: str
    email: str
    name: Optional[str] = None


class UserResponse(BaseModel):
    id: str
    email: str
    name: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True  # This enables reading from ORM objects


@router.post("/register")
async def register_user(request: UserRegistrationRequest, session: Session = Depends(get_session)):
    """
    Register a new user with email and password.
    Creates a user in the database with hashed password.
    """
    logger.info(f"Received registration request for email: {request.email}")

    try:
        # Check if user already exists
        existing_user = session.exec(select(User).where(User.email == request.email)).first()
        if existing_user:
            logger.warning(f"Registration failed: User with email {request.email} already exists")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists"
            )

        # Create new user with hashed password
        hashed_password = get_password_hash(request.password)
        logger.info(f"Hashed password for user: {request.email}")

        db_user = User(
            email=request.email,
            hashed_password=hashed_password,
            name=request.name
        )

        session.add(db_user)
        session.commit()

        # Get the user data before any potential serialization issues
        user_data = {
            "id": str(db_user.id),
            "email": db_user.email,
            "name": db_user.name,
            "created_at": db_user.created_at.isoformat() if hasattr(db_user.created_at, 'isoformat') else str(db_user.created_at)
        }

        print(f"User saved to DB: {user_data['id']}, {user_data['email']}")
        logger.info(f"Successfully registered user: {user_data['id']}, email: {user_data['email']}")

        return user_data

    except HTTPException:
        session.rollback()
        raise
    except Exception as e:
        logger.error(f"Registration error for {request.email}: {str(e)}", exc_info=True)
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Registration failed due to server error"
        )


@router.post("/login", response_model=TokenResponse)
async def login_user(request: UserLoginRequest, session: Session = Depends(get_session)):
    """
    Authenticate user and return JWT token.
    Verifies credentials against the database.
    """
    logger.info(f"Login attempt for user: {request.email}")

    try:
        # Find user by email
        user = session.exec(select(User).where(User.email == request.email)).first()

        if not user or not verify_password(request.password, user.hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Create access token
        access_token = create_access_token(
            user_id=user.id,
            email=user.email
        )

        logger.info(f"Successful login for user: {request.email}")
        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user_id": user.id,
            "email": user.email,
            "name": user.name
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Login error for {request.email}: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Login failed due to server error: {str(e)}"
        )


@router.get("/token", response_model=TokenResponse)
async def get_token():
    """
    Retrieve JWT token from session.
    This endpoint would be used to get a JWT token from an existing session.
    For this demo, we're simulating the process.
    """
    # In a real implementation, this would extract user info from the session
    # and create a new JWT token

    # For this demo, we'll return a mock token
    # In a real app, you'd extract user info from the session
    access_token = create_access_token(
        user_id="mock_user_id",
        email="mock@example.com"
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }