"""Authentication routes for user registration and sign-in."""

import os
from datetime import timedelta
from typing import Annotated

import bcrypt
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, EmailStr, Field

from ..deps.auth import create_access_token, verify_jwt_token
from ..deps.dependencies import get_current_user

router = APIRouter(prefix="/api/users", tags=["authentication"])

# In-memory user storage for demo (replace with database in production)
# This is a temporary store for Phase II - use a real database in Phase III
users_db: dict[str, dict] = {}


class SignUpRequest(BaseModel):
    """Request body for user registration."""

    email: EmailStr
    password: str = Field(min_length=8)
    name: str = Field(min_length=1, max_length=100)


class SignUpResponse(BaseModel):
    """Response body for successful registration."""

    id: str
    email: str
    name: str
    created_at: str


class SignInRequest(BaseModel):
    """Request body for user sign-in."""

    email: EmailStr
    password: str


class SignInResponse(BaseModel):
    """Response body for successful sign-in."""

    access_token: str
    token_type: str = "bearer"
    user: dict


def hash_password(password: str) -> str:
    """Hash a password using bcrypt."""
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash."""
    return bcrypt.checkpw(plain_password.encode(), hashed_password.encode())


@router.post("/register", response_model=SignUpResponse, status_code=status.HTTP_201_CREATED)
async def register(request: SignUpRequest):
    """Register a new user.

    Creates a new user account with the provided email, password, and name.

    Returns:
        The created user's ID, email, name, and creation timestamp.

    Raises:
        HTTPException: 400 if email already exists.
    """
    # Check if email already exists
    for user in users_db.values():
        if user["email"] == request.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered",
            )

    # Create user
    import uuid
    from datetime import datetime

    user_id = str(uuid.uuid4())
    users_db[user_id] = {
        "id": user_id,
        "email": request.email,
        "name": request.name,
        "password_hash": hash_password(request.password),
        "created_at": datetime.utcnow().isoformat(),
    }

    return SignUpResponse(
        id=user_id,
        email=request.email,
        name=request.name,
        created_at=users_db[user_id]["created_at"],
    )


@router.post("/signin", response_model=SignInResponse)
async def signin(request: SignInRequest):
    """Sign in a user.

    Authenticates user credentials and returns a JWT access token.

    Returns:
        The access token and user information.

    Raises:
        HTTPException: 401 if credentials are invalid.
    """
    # Find user by email
    user = None
    for u in users_db.values():
        if u["email"] == request.email:
            user = u
            break

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    # Verify password
    if not verify_password(request.password, user["password_hash"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    # Generate access token
    access_token = create_access_token(
        user_id=user["id"],
        email=user["email"],
    )

    return SignInResponse(
        access_token=access_token,
        user={
            "id": user["id"],
            "email": user["email"],
            "name": user["name"],
        },
    )


@router.get("/me")
async def get_me(current_user_id: str = Depends(get_current_user)):
    """Get the current authenticated user's information.

    Returns:
        The current user's details.

    Raises:
        HTTPException: 401 if not authenticated.
    """
    user = users_db.get(current_user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return {
        "id": user["id"],
        "email": user["email"],
        "name": user["name"],
        "created_at": user["created_at"],
    }
