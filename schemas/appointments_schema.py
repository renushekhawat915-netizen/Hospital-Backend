from pydantic import BaseModel

class AppointmentCreate(BaseModel):
    patient_id : int
    doctor_id : int
    date : str
    status : str

class AppointmentResponse(BaseModel):
     id : int
     patient_id : int
     doctor_id : int
     date : str
     status : str

     class config:
        from_attributes : True