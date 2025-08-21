from fastapi import FastAPI, HTTPException,Depends,status
from . import crud, models, schemas
from .database import engine, session_local
from sqlalchemy.orm import Session
from fastapi.responses import RedirectResponse

app = FastAPI()
models.Base.metadata.create_all(bind=engine)

def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()

@app.post('/shorten_url', response_model=schemas.URL)
def create(target: schemas.CreateURL , db: Session=Depends(get_db)):
    return crud.create_shorten_url(db=db,target=target)

@app.get('/info/{shorten_url}', response_model=schemas.URL)
def search(shorten: str, db: Session=Depends(get_db)):
    data = crud.find_url_infor_by_shorten(db=db, shorten=shorten)
    if data is None:
        raise HTTPException(status_code=404,detail=f"{shorten} not found")
    return data

@app.get('/{shorten_url}', response_class=RedirectResponse, status_code=status.HTTP_307_TEMPORARY_REDIRECT)
def redirect(shorten_url: str, db: Session=Depends(get_db)):
    data = crud.update_click(db,shorten_url)
    if data is None:
        raise HTTPException(status_code=404,detail=f"can't redirect {shorten_url}")
    return data.target_url

