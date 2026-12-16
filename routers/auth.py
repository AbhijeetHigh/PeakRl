from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
import models,schemas
from database import get_db
from ratelimit import limit
import os, jwt
from datetime import datetime, timedelta, timezone
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

SECRET = os.environ["SECRET_KEY"]
bearer = HTTPBearer(auto_error=False)
router = APIRouter(prefix="/auth", tags=["auth"])
ph =PasswordHasher()

@router.post("/signup", response_model=schemas.UserResponse, status_code=201,
             dependencies=[Depends(limit("signup", 5, 60))])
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

@router.post("/login", response_model=schemas.Token, dependencies=
             [Depends(limit("login",5 , 60))])
def login(data: schemas.UserLogin, db: Session = Depends(get_db)):
    user = db.query(models.User).filter_by(email= data.email.lower()).first()
    ok=False
    if user:
        try:
            ok = ph.verify(user.hashed_password,data.password)
        except VerifyMismatchError:
            pass
    if not ok:
        raise HTTPException(401, "wrong email or password")
    exp = datetime.now(timezone.utc) + timedelta(minutes=60)
    token = jwt.encode({"sub": str(user.id), "exp": exp}, SECRET, algorithm="HS256")
    return {"access_token": token, "token_type": "bearer"}
def current_user(cred: HTTPAuthorizationCredentials = Depends(bearer),
                 db: Session = Depends(get_db)):
    if cred is None:
        return None
    try:
        payload = jwt.decode(cred.credentials, SECRET, algorithms=["HS256"])
    except jwt.PyJWKError:
        raise HTTPException(401, "invalid pr expired token")
    user = db.get(models.User, int(payload["sub"]))
    if user is None:
        raise HTTPException(401, "user not found")
    return user

def require_user(user = Depends(current_user)):
    if user is None:
        raise HTTPException(401, "login required")
    return user

