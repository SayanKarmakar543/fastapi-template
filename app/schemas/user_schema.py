from pydantic import BaseModel, EmailStr, Field

from app.models.enums import UserRole


class UserBase(BaseModel):
    username: str
    email: EmailStr
    role: UserRole = UserRole.USER

class UserCreate(UserBase):
    hashed_password: str = Field(..., min_length=6)

class UserUpdate(UserBase):
    pass

class UserResponse(UserBase):
    pass