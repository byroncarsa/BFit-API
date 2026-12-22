from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import Optional, Annotated, List
from pydantic import EmailStr
from fastapi import Query
from datetime import datetime
from app.models import UserORM, MemberORM, WeightORM

class WeightRepository:
    def __init__(self, db: Session):
        self.db = db
        
        
    def get(self, weight_id: int) -> Optional[WeightORM]:
        weight_find = select(WeightORM).where(WeightORM.id == weight_id)
        return self.db.execute(weight_find).scalar_one_or_none()
    
    
    def search(
        self,
        offset: int = 0,
        limit: Annotated[int, Query(le=100)] = 100
    ) -> List[WeightORM]:
        statement = select(WeightORM).order_by(WeightORM.id).offset(offset).limit(limit)
        weight = self.db.scalars(statement).all()
        return weight


    def create_weight(self, weight: float, measured_on: datetime, member_id: int) -> WeightORM:
        weight = WeightORM(
            weight = weight,
            measured_on = measured_on,
            member_id = member_id
        ) 
        self.db.add(weight)
        self.db.flush()
        self.db.refresh(weight)
        return weight
    
    
    def update_weight(self, weight: WeightORM, updates: dict) -> WeightORM:
        for key, value in updates.items():
            setattr(weight, key, value)
        return weight
        
    
    def delete_weight(self, weight: WeightORM) -> None:
        self.db.delete(weight)