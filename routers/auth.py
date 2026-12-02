from argon2 import PasswordHasher
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
import models,schemas
from database import get_db

router = APIRouter(prefix="/auth", tags=["auth"])
ph =PasswordHasher()

@router.post("/signup", response_model=schemas.UserResponse, status_code=201)
def signup(data: schemas.UserCreate, db: Session = Depends(get_db)):
    user = models.User(email = data.email.lower(), hashed_password=ph.hash(data.password))
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, " email already registered")
    db.refresh(user)
    return user
