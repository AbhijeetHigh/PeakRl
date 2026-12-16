from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import get_db
import models, schemas
from utils import id_to_base62
import os
from routers.auth import current_user, require_user
import cache
from ratelimit import limit

router = APIRouter(prefix="/urls",tags=["URLs"])
@router.post("/shorten",response_model=schemas.URLResponse,
             dependencies=[Depends(limit("shorten", 20, 60))])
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
def my_urls(trash: bool = False,user = Depends(require_user), db: Session= Depends(get_db)):
    col = models.URL.deleted_at
    rows = models.URL.deleted_at
    rows = (db.query(models.URL)
              .filter(models.URL.owner_id == user.id,
                      col.isnot(None) if trash else col.is_(None))
              .all())
    return [{"short_code": r.short_code, "target_url": r.target_url} for r in rows]

def owned(code:str, user, db: Session, trashed: bool):
    col = models.URL.deleted_at
    row = (db.query(models.URL).filter(models.URL.short_code == code,
                                       models.URL.owner_id == user.id,
                                       col.isnot(None) if trashed else col.is_(None))
                                .first())
    if not row:
        raise HTTPException(404,"link not found")
    return row

@router.delete("/{code}", status_code=204)
def soft_delete(code: str, user=Depends(require_user), db: Session=Depends(get_db)):
    owned(code, user, db, trashed=False).deleted_at=func.now()
    db.commit()
    cache.drop(code)

@router.post("/{code}/restore", status_code=204)
def restore(code: str, user=Depends(require_user), db: Session=Depends(get_db)):
    owned(code, user, db, trashed=True).deleted_at = None
    db.commit()
    cache.drop(code)

@router.delete("/{code}/permanent", status_code=204)
def hard_delete(code: str, user=Depends(require_user), db: Session=Depends(get_db)):
    db.delete(owned(code, user, db, trashed=True))
    db.commit()
    cache.drop(code)
