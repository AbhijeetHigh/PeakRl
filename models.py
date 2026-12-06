from sqlalchemy import  Integer , String , ForeignKey, DateTime, func
from sqlalchemy.orm import relationship, Mapped, mapped_column
from database import Base
from datetime import datetime

class User(Base):
    __tablename__ ="users"

    id: Mapped[int] = mapped_column(Integer,primary_key=True)
    email: Mapped[str] = mapped_column(String, unique=True,index=True)
    hashed_password: Mapped[str] = mapped_column(String)

    urls = relationship("URL", back_populates="owner")

class URL(Base):
    __tablename__="urls"

    id: Mapped[int]= mapped_column(Integer, primary_key=True, index=True,autoincrement=True)
    target_url: Mapped[str] = mapped_column(String,nullable=False)
    short_code: Mapped[str | None] = mapped_column(String, unique=True, index=True)
    created_at: Mapped[DateTime] = mapped_column(DateTime,server_default=func.now())
    owner_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("users.id"))
    deleted_at: Mapped[datetime | None]= mapped_column(DateTime)

    owner = relationship("User", back_populates="urls")
