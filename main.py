from fastapi import FastAPI , Depends, HTTPException
from database import engine , get_db
import models
from routers import urls, auth
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="intial url shortener")

app.include_router(urls.router)
app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "API configued"}

@app.get("/{code}")
def redirect(code: str,db: Session= Depends(get_db)):
    url = db.query(models.URL).filter_by(short_code=code).first()
    if not url:
        raise HTTPException(404)
    return RedirectResponse(url.target_url)

