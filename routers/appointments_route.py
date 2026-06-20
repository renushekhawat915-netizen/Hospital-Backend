from fastapi import APIRouter , Depends
from sqlalchemy.orm import Session
from typing import List
from schemas.appointments_schema import AppointmentCreate ,AppointmentResponse
import crud
from database import get_db

router = APIRouter()

@router.post("/appointments" , response_model = AppointmentResponse)
def create_appointment(appointment : AppointmentCreate , db : Session = Depends(get_db)):
    return create_appointment(db , appointment)

@router.get("/appointments" , response_model = AppointmentResponse)
def get_appointments(appointment : AppointmentCreate, db: Session = Depends(get_db)):
    return get_appointments(db , appointment)

@router.get("/appointments / {appointment_id}" , response_model = AppointmentResponse)
def get_appointment(appointment_id:int,  appointment : AppointmentCreate, db: Session = Depends(get_db)):
    return get_appointment(db , appointment_id)


@router.put("/appointments / {appointment_id}" , response_model = AppointmentResponse)
def update_appointment(appointment_id:int,  appointment : AppointmentCreate, db: Session = Depends(get_db)):
    return update_appointment(db ,appointment_id, appointment)

@router.delete("/appointments / {appointment_id}" , response_model =AppointmentResponse)
def delete_appointment(appointment_id:int,  appointment : AppointmentCreate, db: Session = Depends(get_db)):
    return delete_appointment(db , appointment)

