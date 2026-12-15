from pydantic import BaseModel, Field

class MemberBase(BaseModel):
    name: str = Field(index=True)
    birth_date: str = Field(default=None, index=True)
    height: float = Field(default=None, index=True)
    target_weight: float = Field(default=None, index=True)
    
    
class MemberPublic(MemberBase):
    id: int
    user_id: int

class MemberCreate(MemberBase):
    user_id: int = Field(gt=0)

class MemberUpdate(MemberBase):
    name: str = None
    birth_date: str = None
    height: float = None
    target_weight: float = None