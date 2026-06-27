from sqlalchemy.orm import declarative_base

Base = declarative_base()

# Import models so Alembic sees them
from app.models.user import User
