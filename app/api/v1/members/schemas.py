from pydantic import BaseModel, ConfigDict, EmailStr
from datetime import datetime

class MemberBase(BaseModel):
    name: str 
    birth_date: datetime 
    height: float 
    target_weight: float 
    
    
class MemberPublic(MemberBase):
    id: int
    user_id: int
    
    

class MemberCreate(MemberBase):
    user_id: int
    


class MemberUpdate(MemberBase):
    pass