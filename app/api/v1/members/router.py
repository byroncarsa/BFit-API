from fastapi import APIRouter, Query, Depends, Path, HTTPException, status
from typing import Annotated
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.core.db import get_db
from .schemas import (MemberPublic, MemberCreate, MemberUpdate)
from .repository import MemberRepository
from app.core.security import get_current_user

router = APIRouter(prefix="/members", tags=["members"])

# Read Members
@router.get("", response_model=list[MemberPublic])
def read_members(
    db: Session = Depends(get_db),
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100
):
    repository = MemberRepository(db)
    items = repository.search(offset, limit)
    return items


# Read Member
@router.get("/{member_id}", response_model=MemberPublic)
def read_member(
    member_id: Annotated[int, Path(title="Id of member to find", ge=1)], 
    db: Session = Depends(get_db)
):
    repository = MemberRepository(db)
    member = repository.get(member_id)
    
    if not member:
        raise HTTPException(status_code=404, detail="member not found")
    
    return MemberPublic.model_validate(member, from_attributes=True)
    
    
# # Create Member
# @router.post("", response_model=MemberPublic, status_code=status.HTTP_201_CREATED)
# def create_member(member: MemberCreate, db: Session = Depends(get_db)):
#     repository = MemberRepository(db)
    
#     try:
#         member = repository.create_member(
#             name = member.name,
#             birth_date = member.birth_date,
#             height = member.height,
#             target_weight = member.target_weight,
#             user_id = member.user_id
#         )
        
#         db.commit()
#         db.refresh(member)
#         return member
#     except SQLAlchemyError:
#         db.rollback()
#         raise HTTPException(status_code=500, detail="Error creating the member")
    

# Create Member
@router.post("", response_model=MemberPublic, status_code=status.HTTP_201_CREATED)
def create_member(member: MemberCreate, db: Session = Depends(get_db), userr = Depends(get_current_user)):
    repository = MemberRepository(db)
    
    try:
        member = repository.create_member(
            name = member.name,
            birth_date = member.birth_date,
            height = member.height,
            target_weight = member.target_weight,
            user_id = member.user_id
            # user_id = userr.id
        )
        
        db.commit()
        db.refresh(member)
        return member
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error creating the member")



# Update Member
@router.put("/{member_id}", response_model=MemberPublic)
def update_member(
    member_id: Annotated[int, Path(title="The id of the member to edit", ge= 1)], 
    data: MemberUpdate,
    db: Session = Depends(get_db)
):  
    repository = MemberRepository(db)
    member = repository.get(member_id)
    
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    
    try:
        updates = data.model_dump(exclude_unset=True)
        member = repository.update_member(member, updates)
        db.commit()
        db.refresh(member)
        return member
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error creating the member")


# Delete Member
@router.delete("/{member_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_member(member_id: int, db: Session = Depends(get_db)):
    repository = MemberRepository(db)
    member = repository.get(member_id)
    
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")

    try:
        repository.delete_member(member)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="error deleting member")


