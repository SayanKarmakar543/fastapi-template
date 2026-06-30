from typing import Annotated

from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from starlette import status

from app.dependencies.database import db_dependency
from app.core.security import decode_token
from app.models.enums import UserRole
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.auth_schema import TokenPayload


oauth2_bearer = OAuth2PasswordBearer(
    tokenUrl="/api/v1/auth/login"
)


async def get_current_user(
    db: db_dependency,
    token: str = Depends(oauth2_bearer),
) -> User:
    """
    Validate JWT and return the authenticated user.
    """

    payload: TokenPayload | None = decode_token(token)

    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user_repo = UserRepository(db)

    user = await user_repo.get_by_id(payload.id)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user


async def get_current_active_user(
    current_user: Annotated[User, Depends(get_current_user)],
) -> User:
    """
    Ensure the authenticated user is active.
    """

    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Inactive user",
        )

    return current_user


async def admin_only(
    current_user: Annotated[User, Depends(get_current_active_user)],
) -> User:
    """
    Allow access only to admin users.
    """

    if current_user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required",
        )

    return current_user


# Reusable dependency aliases

user_dependency = Annotated[
    User,
    Depends(get_current_user),
]

active_user_dependency = Annotated[
    User,
    Depends(get_current_active_user),
]

admin_dependency = Annotated[
    User,
    Depends(admin_only),
]