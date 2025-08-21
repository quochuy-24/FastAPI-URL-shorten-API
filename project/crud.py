from sqlalchemy.orm import Session
from . import models, schemas
import string
import secrets

def create_short_key(length: int = 6) -> str:
    alphabet = string.ascii_letters + string.digits
    short_key = "".join(secrets.choice(alphabet) for _ in range (length))
    return short_key

def find_url_infor_by_shorten(db: Session, shorten: str):
    return db.query(models.URL).filter(models.URL.short_key == shorten).first()

def find_url_infor_by_target_url(db: Session, target: str):
    return db.query(models.URL).filter(models.URL.target_url == target).first()

def create_shorten_url(db: Session, target: schemas.CreateURL):
    data = find_url_infor_by_target_url(db, str(target.target_url))
    if data:
        return data
    shorten_url = create_short_key()
    while find_url_infor_by_shorten(db,shorten_url):
        shorten_url = create_short_key()
    new_data = models.URL(short_key=shorten_url, target_url = str(target.target_url))
    db.add(new_data)
    db.commit()
    db.refresh(new_data)
    return new_data

def update_click(db:Session, shorten: str):
    data = find_url_infor_by_shorten(db,shorten)
    if data:
        data.clicks += 1
        db.commit()
        db.refresh(data)
    return data

