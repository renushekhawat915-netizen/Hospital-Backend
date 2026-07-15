from fastapi import APIRouter , Depends
from sqlalchemy.orm import Session
from typing import List
from schemas.doctors_schema import DoctorCreate ,DoctorResponse , UpdateDoctor
import cruds.doctor_crud as crud
from database import get_db

router = APIRouter(tags=["Doctor"])

@router.post("/doctors" , response_model =DoctorResponse)
def create_doctor(doctor : DoctorCreate , db : Session = Depends(get_db)):
    return crud.create_doctor( doctor , db)

@router.get("/doctor" , response_model = List[DoctorResponse])
def get_doctors( db : Session = Depends(get_db)):
    return crud.get_doctors(db )

@router.get("/doctor/{doctor_id}" , response_model=DoctorResponse)
def get_doctor(doctor_id : int , db : Session = Depends(get_db)):
    return  crud.get_doctor( doctor_id , db)

@router.put("/doctor/{doctor_id}" , response_model = DoctorResponse)
def update_doctor(doctor_id : int , doctor : UpdateDoctor , db : Session =Depends(get_db)):
    return crud.update_doctor( doctor_id , doctor , db)

@router.delete("/doctor/{doctor_id}" )
def delete_doctor(doctor_id:int , db : Session = Depends(get_db)):
    return crud.delete_doctor( doctor_id , db)
      