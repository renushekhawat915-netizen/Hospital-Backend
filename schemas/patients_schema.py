from pydantic import BaseModel

class PatientCreate(BaseModel):
    name : str
    age : int
    gender : str
    city : str
    weight : float
    height : float
    bmi : float

class PatientResponse(BaseModel):
    id : int
    name : str
    age : int
    gender : str
    city : str
    weight : float
    height : float
    bmi : float

    class config:
        from_attributes : True


