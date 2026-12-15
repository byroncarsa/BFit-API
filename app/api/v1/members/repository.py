from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import Optional
from app.models import UserORM, MemberORM, WeightORM

class MemberRepository:
    def __init__(self, db: Session):
        self.db = db
        
    def get(self, member_id: int) -> Optional[MemberORM]:
        member_find = select(MemberORM).where(MemberORM.id == member_id)
        return self.db.execute(member_find).scalar_one_or_none()