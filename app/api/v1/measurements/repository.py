from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import Optional, Annotated, List
from pydantic import EmailStr
from fastapi import Query
from datetime import datetime
from app.models import UserORM, MemberORM, WeightORM, MeasurementORM

class MeasurementRepository:
    def __init__(self, db: Session):
        self.db = db
        
        
    def get(self, measurement_id: int) -> Optional[MeasurementORM]:
        measurement_find = select(MeasurementORM).where(MeasurementORM.id == measurement_id)
        return self.db.execute(measurement_find).scalar_one_or_none()
    
    
    def search(
        self,
        offset: int = 0,
        limit: Annotated[int, Query(le=100)] = 100
    ) -> List[MeasurementORM]:
        statement = select(MeasurementORM).order_by(MeasurementORM.id).offset(offset).limit(limit)
        measurement = self.db.scalars(statement).all()
        return measurement


    def create_measurement(
        self, 
        measured_on: datetime, 
        chest: float, 
        waist: float,
        hip: float,
        left_arm: float,
        right_arm: float,
        left_forearm: float,
        right_foreamr: float,
        left_thigh: float,
        right_thigh: float,
        left_calf: float,
        right_calf: float,
        member_id: int
    ) -> MeasurementORM:
        measurement = MeasurementORM(
            measured_on = measured_on,
            chest = chest,
            waist = waist,
            hip = hip,
            left_arm = left_arm,
            right_arm = right_arm,
            left_forearm = left_forearm,
            right_foreamr = right_foreamr,
            left_thigh = left_thigh,
            right_thigh = right_thigh,
            left_calf = left_calf,
            right_calf = right_calf,
            member_id = member_id
        ) 
        self.db.add(measurement)
        self.db.flush()
        self.db.refresh(measurement)
        return measurement
    
    
    def update_measurement(self, measurement: MeasurementORM, updates: dict) -> MeasurementORM:
        for key, value in updates.items():
            setattr(measurement, key, value)
        return measurement
        
    
    def delete_measurement(self, measurement: MeasurementORM) -> None:
        self.db.delete(measurement)