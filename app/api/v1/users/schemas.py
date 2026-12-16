from pydantic import BaseModel, ConfigDict, EmailStr
from datetime import datetime

class UserBase(BaseModel):
    name: str 
    email: EmailStr 
    
    
class UserPublic(UserBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
    
    
class UserCreate(UserBase):
    password_hashed: str
    

class UserUpdate(UserBase):
    pass