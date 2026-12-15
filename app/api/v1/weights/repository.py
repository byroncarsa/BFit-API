from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import Optional
from app.models import UserORM, MemberORM, WeightORM

class WeightRepository:
    def __init__(self, db: Session):
        self.db = db
        
    def get(self, weight_id: int) -> Optional[WeightORM]:
        weight_find = select(WeightORM).where(WeightORM.id == weight_id)
        return self.db.execute(weight_find).scalar_one_or_none()