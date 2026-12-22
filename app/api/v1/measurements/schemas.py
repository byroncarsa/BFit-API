from pydantic import BaseModel, ConfigDict
from datetime import datetime

class MeasurementBase(BaseModel):
    measured_on: datetime
    chest: float
    waist: float
    hip: float
    left_arm: float
    right_arm: float
    left_forearm: float
    right_foreamr: float
    left_thigh: float
    right_thigh: float
    left_calf: float
    right_calf: float
    
class MeasurementPublic(MeasurementBase):
    id: int
    member_id: int
    model_config = ConfigDict(from_attributes=True)

class MeasurementCreate(MeasurementBase):
    member_id: int

class MeasurementUpdate(MeasurementBase):
    pass
