from fastapi import APIRouter , Depends
from sqlalchemy.orm import Session
from typing import List
from schemas.doctors_schema import DoctorCreate ,DoctorResponse
import crud
from database import get_db

router = APIRouter()

@router.post("/doctors" , response_model =DoctorResponse)
def create_doctor(doctor : DoctorCreate , db : Session = Depends(get_db)):
    return crud.create_doctor(db , doctor)

@router.get("/doctor" , response_model = DoctorResponse)
def get_doctors( db : Session = Depends(get_db)):
    return crud.get_doctor(db  )

@router.get("/doctor / {doctor_id}" , response_model=DoctorResponse)
def get_doctor(doctor_id : int , doctor : DoctorCreate , db : Session = Depends(get_db)):
    return  crud.get_doctor(db , doctor_id)

@router.put("/doctor / {doctor_id}" , response_model = DoctorResponse)
def update_doctor(doctor_id : int , doctor : DoctorCreate , db : Session =Depends(get_db)):
    return crud.update_doctor(
        db , doctor_id , doctor
    )

@router.delete("/doctor / {doctor_id}" )
def delete_doctor(doctor_id:int , doctor :DoctorCreate , db : Session = Depends(get_db)):
    return crud.delete_doctor(db  , doctor_id)
      