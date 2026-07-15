from pydantic import BaseModel
from typing import Optional

class AppointmentCreate(BaseModel):
    patient_id : int
    doctor_id : int
    date : str
    status : str

class UpdateAppointment(BaseModel):
    status :str

class AppointmentResponse(BaseModel):
     id : int
     patient_id : Optional[int] = None
     doctor_id : Optional[int] = None
     date : Optional[str] = None
     status : Optional[str] = None

     class Config:
        from_attributes = True