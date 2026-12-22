from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import Optional, Annotated, List
from pydantic import EmailStr
from fastapi import Query
from datetime import datetime
from app.models import UserORM, MemberORM, WeightORM, ProgressPhotoORM

class ProgressPhotoRepository:
    def __init__(self, db: Session):
        self.db = db
        
        
    def get(self, progress_photo_id: int) -> Optional[ProgressPhotoORM]:
        progress_photo_find = select(ProgressPhotoORM).where(ProgressPhotoORM.id == progress_photo_id)
        return self.db.execute(progress_photo_find).scalar_one_or_none()
    
    
    def search(
        self,
        offset: int = 0,
        limit: Annotated[int, Query(le=100)] = 100
    ) -> List[ProgressPhotoORM]:
        statement = select(ProgressPhotoORM).order_by(ProgressPhotoORM.id).offset(offset).limit(limit)
        progress_photo = self.db.scalars(statement).all()
        return progress_photo


    def create_progress_photo(self, storage_key: str, taken_on: datetime, pose: str, created_at: datetime) -> ProgressPhotoORM:
        progress_photo = ProgressPhotoORM(
            storage_key = storage_key,
            taken_on = taken_on,
            pose = pose,
            created_at = created_at
        ) 
        self.db.add(progress_photo)
        self.db.flush()
        self.db.refresh(progress_photo)
        return progress_photo
    
    
    def update_progress_photo(self, progress_photo: ProgressPhotoORM, updates: dict) -> ProgressPhotoORM:
        for key, value in updates.items():
            setattr(progress_photo, key, value)
        return progress_photo
        
    
    def delete_progress_photo(self, progress_photo: ProgressPhotoORM) -> None:
        self.db.delete(progress_photo)