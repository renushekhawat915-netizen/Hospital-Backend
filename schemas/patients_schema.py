from pydantic import BaseModel
from typing import Optional

class PatientCreate(BaseModel):
    name : str
    age : int
    gender : str
    city : str
    weight : float
    height : float

class UpdatePatient(BaseModel):
    name : str
    age : int
    gender : str
    city : str
    weight : float
    height : float
  

class PatientResponse(BaseModel):
    id : int
    name : Optional[str] = None
    age : Optional[int] = None
    gender : Optional[str] = None
    city : Optional[str] = None
    weight : Optional[float] = None
    height : Optional[float] = None
    bmi : Optional[float] = None

    class Config:
        from_attributes = True


