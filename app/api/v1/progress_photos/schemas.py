from pydantic import BaseModel, ConfigDict
from datetime import datetime

class ProgressPhotoBase(BaseModel):
    storage_key: str
    taken_on: datetime
    pose: str
    created_at: datetime
    
class ProgressPhotoPublic(ProgressPhotoBase):
    id: int
    member_id: int
    model_config = ConfigDict(from_attributes=True)

class ProgressPhotoCreate(ProgressPhotoBase):
    progress_photo_id: int

class ProgressPhotoUpdate(ProgressPhotoBase):
    pass
