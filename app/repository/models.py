import uuid
from sqlalchemy import String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class Users(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True, nullable=False)
    login: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    password: Mapped[str] = mapped_column(Text, nullable=False)
    role: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(150), nullable=False)

class Refresh(Base):
    __tablename__ = "refresh"
    token: Mapped[str] = mapped_column(Text, nullable=False)

class Product(Base):
    __tablename__ = "productes"
    id: Mapped[int] = mapped_column(primary_key=True, nullable=False)
    seller: Mapped[Users]
    price: Mapped[int] = mapped_column(nulladble=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)