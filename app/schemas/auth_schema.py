from pydantic import BaseModel, EmailStr
from uuid import UUID
from app.models.enums import UserRole
from typing import Literal

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class RegisterRequest(BaseModel):
    username: str
    email: EmailStr
    password: str
    phone: str | None = None

class TokenPayload(BaseModel):
    sub: EmailStr
    id: UUID
    role: UserRole = UserRole.USER
    exp: int

class RefreshTokenRequest(BaseModel):
    refresh_token: str

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: Literal["bearer"] = "bearer"
