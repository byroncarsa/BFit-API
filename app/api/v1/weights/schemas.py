from pydantic import BaseModel, Field

class WeightBase(BaseModel):
    weight: float = Field(index=True)
    date: str = Field(default=None, index=True)
    
class WeightPublic(WeightBase):
    id: int
    member_id: int

class WeightCreate(WeightBase):
    member_id: int = Field(gt=0)

class WeightUpdate(WeightBase):
    weight: float = None
    date: str = None
