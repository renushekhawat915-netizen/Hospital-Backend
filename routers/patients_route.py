from fastapi import APIRouter , Depends
from sqlalchemy.orm import Session
from typing import List
from schemas.patients_schema import PatientCreate ,PatientResponse
import crud
from database import get_db

router = APIRouter()

@router.post("/patients" , response_model= PatientResponse)
def create_patient(Patient :PatientCreate , db : Session = Depends(get_db) ):
    return crud.create_patient(db , patient)

@router.get("/patient" , response_model = List[PatientResponse])
def get_patients(db :Session = Depends(get_db)):
    return crud.get_patients(db)

@router.get("/patient/{patient_id}" , response_model =PatientResponse)
def get_patient(patient_id : int , db : Session = Depends(get_db)):
    return crud.get_patient(db , patient_id)

@router.put("/patient/{patient_id}" , response_model =PatientResponse)
def update_patient(patient_id : int ,patient :PatientCreate , db :Session = Depends(get_db)):
    return crud.update_patient(
        db , patient_id , patient
    )

@router.delete("/patient/{patient_id}" , response_model=PatientResponse)
def delete_patient(patient_id : int , db : Session = Depends(get_db)):
    return crud.delete_patient(patient_id , db)