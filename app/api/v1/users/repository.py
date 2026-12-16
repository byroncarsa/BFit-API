from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import Optional, Annotated, List
from pydantic import EmailStr
from fastapi import Query
from app.models import UserORM, MemberORM, WeightORM

class UserRepository:
    def __init__(self, db: Session):
        self.db = db
        
        
    def get(self, user_id: int) -> Optional[UserORM]:
        user_find = select(UserORM).where(UserORM.id == user_id)
        return self.db.execute(user_find).scalar_one_or_none()
    
    
    def search(
        self,
        offset: int = 0,
        limit: Annotated[int, Query(le=100)] = 100
    ) -> List[UserORM]:
        statement = select(UserORM).order_by(UserORM.id).offset(offset).limit(limit)
        users = self.db.scalars(statement).all()
        return users


    def creat_user(self, name: str, email: EmailStr, password_hashed: str) -> UserORM:
        user = UserORM(
            name = name,
            email = email,
            password_hashed = password_hashed
        ) 
        self.db.add(user)
        self.db.flush()
        self.db.refresh(user)
        return user
    
    
    def update_user(self, user: UserORM, updates: dict) -> UserORM:
        for key, value in updates.items():
            setattr(user, key, value)
        return user
        
    
    def delete_user(self, user: UserORM) -> None:
        self.db.delete(user)