from pydantic import BaseModel, ConfigDict
from datetime import datetime

class WeightBase(BaseModel):
    weight: float
    measured_on: datetime
    
class WeightPublic(WeightBase):
    id: int
    member_id: int
    model_config = ConfigDict(from_attributes=True)

class WeightCreate(WeightBase):
    member_id: int

class WeightUpdate(WeightBase):
    pass
