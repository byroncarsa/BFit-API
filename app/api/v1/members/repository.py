from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import Optional, Annotated, List
from fastapi import Query 
from app.models import UserORM, MemberORM, WeightORM
from datetime import datetime

class MemberRepository:
    def __init__(self, db: Session):
            self.db = db
            
            
    def get(self, member_id: int) -> Optional[MemberORM]:
        member_find = select(MemberORM).where(MemberORM.id == member_id)
        return self.db.execute(member_find).scalar_one_or_none()
    
    
    def search(
        self,
        offset: int = 0,
        limit: Annotated[int, Query(le=100)] = 100
    ) -> List[UserORM]:
        statement = select(MemberORM).order_by(MemberORM.id).offset(offset).limit(limit)
        member = self.db.scalars(statement).all()
        return member


    def create_member(self, name: str, birth_date: datetime, height: float, target_weight: float, user_id: int) -> MemberORM:
        member = MemberORM(
            name = name,
            birth_date = birth_date,
            height = height,
            target_weight = target_weight,
            user_id = user_id
        ) 
        self.db.add(member)
        self.db.flush()
        self.db.refresh(member)
        return member
    
    
    def update_member(self, member: MemberORM, updates: dict) -> MemberORM:
        for key, value in updates.items():
            setattr(member, key, value)
        return member
        
    
    def delete_member(self, member: MemberORM) -> None:
        self.db.delete(member)