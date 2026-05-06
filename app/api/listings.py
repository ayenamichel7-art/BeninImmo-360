from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
import shutil, os

from sqlalchemy.orm import Session
from typing import List

from .. import models, schemas, database

router = APIRouter()

# Dependency
get_db = database.get_db

@router.post("/", response_model=schemas.PropertyRead, status_code=status.HTTP_201_CREATED)
def create_property(prop: schemas.PropertyCreate, db: Session = Depends(get_db)):
    db_prop = models.Property(**prop.dict(exclude={"photos"}))
    db.add(db_prop)
    db.commit()
    db.refresh(db_prop)
    # handle photos
    for photo in prop.photos:
        db_photo = models.Photo(url=photo.url, property_id=db_prop.id)
        db.add(db_photo)
    db.commit()
    db.refresh(db_prop)
    return db_prop

@router.get("/", response_model=List[schemas.PropertyRead])
def list_properties(min_price: float = None, max_price: float = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    query = db.query(models.Property)
    if min_price is not None:
        query = query.filter(models.Property.price >= min_price)
    if max_price is not None:
        query = query.filter(models.Property.price <= max_price)
    return query.offset(skip).limit(limit).all()

@router.post("/upload", response_model=dict)
def upload_photo(file: UploadFile = File(...)):
    upload_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../uploads"))
    os.makedirs(upload_dir, exist_ok=True)
    file_path = os.path.join(upload_dir, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    # In a real app you’d serve files via a static route; here we return a relative path
    return {"url": f"/uploads/{file.filename}"}

