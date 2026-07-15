from pydantic import BaseModel
from typing import Optional

class DoctorCreate(BaseModel):
    name : str
    specialization : str
    experiences : int

class UpdateDoctor(BaseModel):
    name : str
    specialization : str
    experiences : int

class DoctorResponse(BaseModel):
     id : int
     name : Optional[str] = None
     specialization : Optional[str] = None
     experiences : Optional[int] = None

     class Config:
        from_attributes = True