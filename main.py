from fastapi import FastAPI , Depends, HTTPException
from database import engine , get_db
import models
import cache
from routers import urls, auth
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from fastapi.responses import FileResponse, RedirectResponse

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="intial url shortener")

app.include_router(urls.router)
app.include_router(auth.router)

@app.get("/", include_in_schema=False)
def home():
    return FileResponse("static/index.html")

@app.get("/{code}")
def redirect(code: str,db: Session= Depends(get_db)):
    target = cache.get(code)
    if target is None:
        url = db.query(models.URL).filter(
            models.URL.short_code == code,
            models.URL.deleted_at.is_(None)
        ).first()
        if not url:
            raise HTTPException(404)
        target = url.target_url
        cache.put(code, target)
    return RedirectResponse(target)

