from datetime import datetime
from pydantic import BaseModel

class HospitalssCreate(BaseModel):
    name: int
    city: int
    established_year: datetime

class HospitalsRead(BaseModel):
    id: int
    name: int
    city: int
    established_year: datetime

    class Config:
        from_attributes = True