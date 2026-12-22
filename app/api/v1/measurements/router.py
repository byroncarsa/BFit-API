from fastapi import APIRouter, Query, Depends, Path, HTTPException, status
from typing import Annotated
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.core.db import get_db
from .schemas import (MeasurementPublic, MeasurementCreate, MeasurementUpdate)
from .repository import MeasurementRepository

router = APIRouter(prefix="/measurements", tags=["measurements"])

# Read Measurements
@router.get("", response_model=list[MeasurementPublic])
def read_measurements(
    db: Session = Depends(get_db),
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100
):
    repository = MeasurementRepository(db)
    items = repository.search(offset, limit)
    return items


# Read Measurement
@router.get("/{measurement_id}", response_model=MeasurementPublic)
def read_measurement(
    measurement_id: Annotated[int, Path(title="Id of measurement to find", ge=1)], 
    db: Session = Depends(get_db)
):
    repository = MeasurementRepository(db)
    measurement = repository.get(measurement_id)
    
    if not measurement:
        raise HTTPException(status_code=404, detail="Measurement not found")
        
    return MeasurementPublic.model_validate(measurement, from_attributes=True)
    

# Create Measurement
@router.post("", response_model=MeasurementPublic, status_code=status.HTTP_201_CREATED)
def create_measurementt(measurement: MeasurementCreate, db: Session = Depends(get_db)):
    repository = MeasurementRepository(db)
    
    try:
        measurement = repository.create_measurement(
            measured_on = measurement.measured_on,
            chest = measurement.chest,
            waist = measurement.waist,
            hip = measurement.hip,
            left_arm = measurement.left_arm,
            right_arm = measurement.right_arm,
            left_forearm = measurement.left_forearm,
            right_foreamr = measurement.right_foreamr,
            left_thigh = measurement.left_thigh,
            right_thigh = measurement.right_thigh,
            left_calf = measurement.left_calf,
            right_calf = measurement.right_calf,
            member_id = measurement.member_id
        )
        
        db.commit()
        db.refresh(measurement)
        return measurement
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error creating the measurement")


# Update Measurements
@router.put("/{measurement_id}", response_model=MeasurementPublic)
def update_measurement(
    measurement_id: Annotated[int, Path(title="The ID of the measurement to edit", ge= 1)], 
    data: MeasurementUpdate,
    db: Session = Depends(get_db)
):  
    repository = MeasurementRepository(db)
    measurement = repository.get(measurement_id)
    
    if not measurement:
        raise HTTPException(status_code=404, detail="Measurement not found")
    
    try:
        updates = data.model_dump(exclude_unset=True)
        measurement = repository.update_measurement(measurement, updates)
        db.commit()
        db.refresh(measurement)
        return measurement
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error creating the measurement")
    

# Delete Measurement
@router.delete("/{measurement_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_measurement(measurement_id: int,  db: Session = Depends(get_db)):
    repository = MeasurementRepository(db)
    measurement = repository.get(measurement_id)
    
    if not measurement:
        raise HTTPException(status_code=404, detail="Measurement not found")

    try:
        repository.delete_measurement(measurement)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error deleting measurement")