from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas
from utils import id_to_base62
import os

router = APIRouter(prefix="/urls",tags=["URLs"])
@router.post("/shorten",response_model=schemas.URLResponse)
def create_short_url(item: schemas.URLCreate, user_id: int, db: Session = Depends(get_db)):
    db_url=models.URL(target_url=str(item.target_url))
    db.add(db_url)
    db.flush()
    db_url.short_code = id_to_base62(db_url.id)
    db.commit()

    return {
        "target_url": db_url.target_url,
        "short_url": f"{os.environ.get('BASE_URL,http://localhost:8000')}/{db_url.short_code}"
    }
