"""Ownership verification dependency."""

from fastapi import Depends, HTTPException, status
from fastapi.params import Path

from .dependencies import get_current_user


async def verify_ownership(
    user_id: str = Path(..., description="The user ID from the URL path"),
    current_user_id: str = Depends(get_current_user),
) -> str:
    """Dependency to verify user owns the requested resource.

    Ensures the user_id in the URL path matches the authenticated user's ID.
    This prevents users from accessing other users' data.

    Args:
        user_id: The user_id from the URL path.
        current_user_id: The authenticated user's ID from JWT.

    Returns:
        The user_id if ownership is verified.

    Raises:
        HTTPException: 403 if user_id mismatch.
    """
    if user_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to access this resource",
        )
    return current_user_id
