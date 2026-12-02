from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas
from utils import id_to_base62
import os
from routers.auth import current_user, require_user

router = APIRouter(prefix="/urls",tags=["URLs"])
@router.post("/shorten",response_model=schemas.URLResponse)
def create_short_url(item: schemas.URLCreate, db: Session = Depends(get_db)
                    ,user = Depends(current_user)):
    db_url=models.URL(target_url=str(item.target_url),
                      owner_id=user.id if user else None)
    db.add(db_url)
    db.flush()
    db_url.short_code = id_to_base62(db_url.id)
    db.commit()

    return {
        "target_url": db_url.target_url,
        "short_url": f"{os.environ.get('BASE_URL', 'http://localhost:8000')}/{db_url.short_code}"
    }

@router.get("/mine")
def my_urls(user = Depends(require_user), db: Session= Depends(get_db)):
    rows = db.query(models.URL).filter_by(owner_id=user.id).all()
    return [{"short_code": r.short_code, "target_url": r.target_url} for r in rows]
