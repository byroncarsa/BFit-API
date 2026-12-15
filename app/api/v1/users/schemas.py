from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

class UserBase(BaseModel):
    name: str = Field(index=True)
    email: str = Field(default=None, index=True)
    password_hashed: str = Field(default=None, index=True)
    created_at: datetime = Field(default=None, index=True)
    model_config = ConfigDict(from_attributes=True)
    
    
class UserPublic(UserBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
    
    
class UserCreate(UserBase):
    pass

class UserUpdate(UserBase):
    name: str = None
    email: str = None
    password_hashed: str = None
    created_at: datetime = None