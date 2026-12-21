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
@router.get("/measurement_id}", response_model=MeasurementPublic)
def read_measurement(
    measurement_id: Annotated[int, Path(title="Id of measurement to find", ge=1)], 
    db: Session = Depends(get_db)
):
    repository = MeasurementRepository(db)
    measurement = repository.get(measurement_id)
    
    if not measurement:
        raise HTTPException(status_code=404, detail="measurement not found")
        
    return MeasurementPublic.model_validate(measurement, from_attributes=True)
    

# Create Measurement
@router.post("", response_model=MeasurementPublic, status_code=status.HTTP_201_CREATED)
def create_measurementt(weight: MeasurementPublic, db: Session = Depends(get_db)):
    repository = MeasurementRepository(db)
    
    try:
        measurement = repository.creat_measurement(
            measured_on = weight.measured_on,
            chest = weight.chest,
            waist = weight.waist,
            hip = weight.hip,
            left_arm = weight.left_arm,
            waright_armist = weight.right_arm,
            left_forearm = weight.left_forearm,
            right_foreamr = weight.right_foreamr,
            left_thigh = weight.left_thigh,
            right_thigh = weight.right_thigh,
            left_calf = weight.left_calf,
            right_calf = weight.right_calf,
            member_id = weight.member_id
        )
        
        db.commit()
        db.refresh(measurement)
        return measurement
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error creating the measurement")


# # Update Weight
# @router.put("/{weight_id}", response_model=WeightPublic)
# def update_weight(
#     weight_id: Annotated[int, Path(title="The ID of the weight to edit", ge= 1)], 
#     data: WeightUpdate,
#     db: Session = Depends(get_db)
# ):  
#     repository = WeightRepository(db)
#     weight = repository.get(weight_id)
    
#     if not weight:
#         raise HTTPException(status_code=404, detail="Weight not found")
    
#     try:
#         updates = data.model_dump(exclude_unset=True)
#         weight = repository.update_weight(weight, updates)
#         db.commit()
#         db.refresh(weight)
#         return weight
#     except SQLAlchemyError:
#         db.rollback()
#         raise HTTPException(status_code=500, detail="Error creating the weight")
    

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
        raise HTTPException(status_code=500, detail="error deleting measurement")