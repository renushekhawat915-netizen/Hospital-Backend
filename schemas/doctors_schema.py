from pydantic import BaseModel

class DoctorCreate(BaseModel):
    name : str
    specialization : str
    status : str

class DoctorResponse(BaseModel):
     id : int
     name : str
     specialization : str
     status : str

     class config:
        from_attributes : True