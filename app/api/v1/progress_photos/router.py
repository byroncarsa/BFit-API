from fastapi import APIRouter, Query, Depends, Path, HTTPException, status
from typing import Annotated
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.core.db import get_db
from .schemas import (ProgressPhotoPublic, ProgressPhotoCreate, ProgressPhotoUpdate)
from .repository import ProgressPhotoRepository

router = APIRouter(prefix="/progress_photos", tags=["progress photos"])

# Read Progress Photos
@router.get("", response_model=list[ProgressPhotoPublic])
def read_progress_photos(
    db: Session = Depends(get_db),
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100
):
    repository = ProgressPhotoRepository(db)
    items = repository.search(offset, limit)
    return items


# Read Progress Photo
@router.get("/{progress_photo_id}", response_model=ProgressPhotoPublic)
def read_progress_photo(
    progress_photo_id: Annotated[int, Path(title="Id of progress photo to find", ge=1)], 
    db: Session = Depends(get_db)
):
    repository = ProgressPhotoRepository(db)
    progress_photo = repository.get(progress_photo_id)
    
    if not progress_photo:
        raise HTTPException(status_code=404, detail="Progress photo not found")
        
    return ProgressPhotoPublic.model_validate(progress_photo, from_attributes=True)
    

# Create Progress photo
@router.post("", response_model=ProgressPhotoPublic, status_code=status.HTTP_201_CREATED)
def create_progress_photo(progress_photo: ProgressPhotoCreate, db: Session = Depends(get_db)):
    repository = ProgressPhotoRepository(db)
    
    try:
        progress_photo = repository.create_progress_photo(
            storage_key = progress_photo.storage_key,
            taken_on = progress_photo.taken_on,
            pose = progress_photo.pose,
            created_at = progress_photo.created_at
        )
        
        db.commit()
        db.refresh(progress_photo)
        return progress_photo
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error creating the progress photo")


# Update Progress photo
@router.put("/{progress_photo_id}", response_model=ProgressPhotoPublic)
def update_weight(
    progress_photo_id: Annotated[int, Path(title="The ID of the progress photo to edit", ge= 1)], 
    data: ProgressPhotoUpdate,
    db: Session = Depends(get_db)
):  
    repository = ProgressPhotoRepository(db)
    progress_photo = repository.get(progress_photo_id)
    
    if not progress_photo:
        raise HTTPException(status_code=404, detail="Progress photo not found")
    
    try:
        updates = data.model_dump(exclude_unset=True)
        progress_photo = repository.update_progress_photo(progress_photo, updates)
        db.commit()
        db.refresh(progress_photo)
        return progress_photo
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error creating the progress photo")
    

# Delete Progress photo
@router.delete("/{progress_photo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_progress_photo(progress_photo_id: int,  db: Session = Depends(get_db)):
    repository = ProgressPhotoRepository(db)
    progress_photo = repository.get(progress_photo_id)
    
    if not progress_photo:
        raise HTTPException(status_code=404, detail="Progress photo not found")

    try:
        repository.delete_weight(progress_photo)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="error deleting progress photo")