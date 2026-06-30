from sqlalchemy import String, Enum
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base_model import BaseModel
from app.models.enums import Role


class User(BaseModel):
    __tablename__ = "users"

    username: Mapped[str] = mapped_column(String(100), unique=True,nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True,nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255),nullable=False)
    phone: Mapped[str] = mapped_column(String(20), nullable=True)
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False)
    role: Mapped[Role] = mapped_column(Enum(Role),default=Role.USER,nullable=False)
