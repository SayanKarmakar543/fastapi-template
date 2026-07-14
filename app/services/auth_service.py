from fastapi import HTTPException

from app.repositories.user_repository import UserRepository
from app.schemas.auth_schema import (
    TokenResponse, 
    RegisterRequest, 
    LoginRequest
)
from app.core.security import (
    hash_password, 
    verify_password, 
    create_access_token,
    create_refresh_token,
)


class AuthService:

    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def login(self, login_request: LoginRequest):
        
        user = await self.user_repo.get_by_email(login_request.email)

        if not user or not verify_password(login_request.password, user.hashed_password):
            raise HTTPException(
                status_code=401,
                detail="Incorrect email or password"
            )

        access_token = create_access_token(
            data={
                "sub": user.email, 
                "id": str(user.id), 
                "role": user.role,
            }
        )

        refresh_token = create_refresh_token(
            data={
                "sub": user.email, 
                "id": str(user.id), 
                "role": user.role
            }
        )

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
        )


    async def register(self, register_request: RegisterRequest):
        if await self.user_repo.exists(email=register_request.email):
            raise HTTPException(
                status_code=400, 
                detail="Email already registered"
            )
        return await self.user_repo.create(obj_in={
            "username": register_request.username,
            "email": register_request.email,
            "hashed_password": hash_password(register_request.password),
        })
    

    async def refresh_token():
        pass


    async def logout():
        pass


    async def verify_user():
        pass
