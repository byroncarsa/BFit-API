from fastapi import APIRouter, Query, Depends, Path, HTTPException, status
from typing import Annotated
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.core.db import get_db
from .schemas import (WeightPublic, WeightCreate, WeightUpdate)
from .repository import WeightRepository

router = APIRouter(prefix="/weights", tags=["weights"])

# Read Weights
@router.get("", response_model=list[WeightPublic])
def read_weights(
    db: Session = Depends(get_db),
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100
):
    repository = WeightRepository(db)
    items = repository.search(offset, limit)
    return items


# Read Weight
@router.get("/{weight_id}", response_model=WeightPublic)
def read_weight(
    weight_id: Annotated[int, Path(title="Id of weight to find", ge=1)], 
    db: Session = Depends(get_db)
):
    repository = WeightRepository(db)
    weight = repository.get(weight_id)
    
    if not weight:
        raise HTTPException(status_code=404, detail="weight not found")
        
    return WeightPublic.model_validate(weight, from_attributes=True)
    

# Create Weight
@router.post("", response_model=WeightPublic, status_code=status.HTTP_201_CREATED)
def create_weight(weight: WeightCreate, db: Session = Depends(get_db)):
    repository = WeightRepository(db)
    
    try:
        weight = repository.create_weight(
            weight = weight.weight,
            measured_on = weight.measured_on,
            member_id = weight.member_id
        )
        
        db.commit()
        db.refresh(weight)
        return weight
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error creating the weight")


# Update Weight
@router.put("/{weight_id}", response_model=WeightPublic)
def update_weight(
    weight_id: Annotated[int, Path(title="The ID of the weight to edit", ge= 1)], 
    data: WeightUpdate,
    db: Session = Depends(get_db)
):  
    repository = WeightRepository(db)
    weight = repository.get(weight_id)
    
    if not weight:
        raise HTTPException(status_code=404, detail="Weight not found")
    
    try:
        updates = data.model_dump(exclude_unset=True)
        weight = repository.update_weight(weight, updates)
        db.commit()
        db.refresh(weight)
        return weight
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error creating the weight")
    

# Delete Weight
@router.delete("/{weight_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_weight(weight_id: int,  db: Session = Depends(get_db)):
    repository = WeightRepository(db)
    weight = repository.get(weight_id)
    
    if not weight:
        raise HTTPException(status_code=404, detail="Weight not found")

    try:
        repository.delete_weight(weight)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="error deleting weight")