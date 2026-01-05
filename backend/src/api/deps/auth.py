"""JWT token verification utilities."""

import os
from datetime import datetime, timedelta
from typing import Any, Dict, Optional

from dotenv import load_dotenv
from jose import JWTError, jwt

# Load environment variables from .env file
load_dotenv()

SECRET_KEY = os.getenv("BETTER_AUTH_SECRET")
ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "15"))

if not SECRET_KEY:
    raise ValueError("BETTER_AUTH_SECRET environment variable is required")


def decode_token(token: str) -> Optional[Dict[str, Any]]:
    """Decode and verify a JWT token.

    Args:
        token: The JWT token string.

    Returns:
        The decoded payload if valid, None if invalid.
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None


def verify_jwt_token(token: str) -> Dict[str, Any]:
    """Verify a JWT token and return the payload.

    Args:
        token: The JWT token string.

    Returns:
        The decoded payload.

    Raises:
        HTTPException: 401 if token is invalid or expired.
    """
    payload = decode_token(token)
    if payload is None:
        from fastapi import HTTPException

        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return payload


def create_access_token(user_id: str, email: str, expires_delta: Optional[timedelta] = None) -> str:
    """Create a JWT access token.

    Args:
        user_id: The user's ID.
        email: The user's email.
        expires_delta: Optional custom expiration time.

    Returns:
        The encoded JWT token.
    """
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode = {
        "sub": user_id,
        "email": email,
        "exp": expire,
        "iat": datetime.utcnow(),
    }

    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
