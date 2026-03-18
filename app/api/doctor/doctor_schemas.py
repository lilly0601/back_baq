from datetime import datetime
from pydantic import BaseModel

class DoctorsCreate(BaseModel):
    full_name: int
    specialization: int
    hospital_id: int

class DoctorsRead(BaseModel):
    id: int
    full_name: int
    specialization: int
    hospital_id: int

    class Config:
        from_attributes = True