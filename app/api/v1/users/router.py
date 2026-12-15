from fastapi import APIRouter, Query, Depends, Path, HTTPException, status
from typing import Annotated
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from app.core.db import get_db
from .schemas import (UserPublic, UserCreate, UserUpdate, UserBase)
from .repository import UserRepository

router = APIRouter(prefix="/users", tags=["users"])

# Read Users
@router.get("", response_model=list[UserPublic])
def read_users(
    db: Session = Depends(get_db),
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100
):
    repository = UserRepository(db)
    items = repository.search(offset, limit)
    return items


# Read Id User
@router.get("/{user_id}", response_model=UserPublic)
def read_user(
    user_id: Annotated[int, Path(title="Id of user to find", ge=1)], 
    db: Session = Depends(get_db)
):
    repository = UserRepository(db)
    user = repository.get(user_id)
    
    if not user:
        raise HTTPException(status_code=404, detail="user not found")
    
    return UserPublic.model_validate(user, from_attributes=True)
    
    
# # Create User
@router.post("", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    repository = UserRepository(db)
    
    try:
        post = repository.creat_user(
            name = user.name,
            email = user.email,
            password_hashed = user.password_hashed,
            created_at = user.created_at
        )
        
        db.commit()
        db.refresh(user)
        return user
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409, detail="The email already exists; try another one."
        ) 
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error creating the user")
    

# Update User
@router.put("/{user_id}", response_model=UserPublic)
def update_user(
    user_id: Annotated[int, Path(title="The ID of the user to be edited", ge= 1)], 
    data: UserUpdate,
    db: Session = Depends(get_db)
):  
    repository = UserRepository(db)
    user = repository.get(user_id)
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    
    for key, value in updates.items():
        setattr(user, key, value)
    
    try:
        updates = data.model_dump(exclude_unset=True)
        user = repository.update_user(user, updates)
        db.commit()
        db.refresh(user)
        return user
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error creating the user")
        

# Delete User
@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    repository = UserRepository(db)
    user = repository.get(user_id)
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    try:
        repository.delete_user(user)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="error deleting user")