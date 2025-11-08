from sqlalchemy import Column, Integer, String
from database import Base
from pydantic import BaseModel

# =======================
# SQLAlchemy Models (DB)
# =======================

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)

# =======================
# Pydantic Models (Schemas)
# =======================

class ProductCreate(BaseModel):
    name: str
    description: str | None = None


class UserCreate(BaseModel):
    username: str
    password: str
