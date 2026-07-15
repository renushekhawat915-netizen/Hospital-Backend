from fastapi import APIRouter , Depends
from sqlalchemy.orm import Session
from schemas.appointments_schema import AppointmentCreate ,AppointmentResponse , UpdateAppointment
import cruds.appointment_crud as crud
from database import get_db

router = APIRouter(tags=["Appointment"])

@router.post("/appointments" , response_model = AppointmentResponse)
def create_appointment(appointment :AppointmentCreate, db : Session = Depends(get_db)):
    return crud.create_appointment(appointment,db)

@router.get("/appointments" )
def get_appointments(db: Session = Depends(get_db)):
    return crud.get_appointments(db)

@router.get("/appointments/{appointment_id}" , response_model = AppointmentResponse)
def get_appointment(appointment_id:int, db: Session = Depends(get_db)):
    return crud.get_appointment( appointment_id , db)

@router.put("/appointments/{appointment_id}" , response_model = AppointmentResponse)
def update_appointment(appointment_id:int, appointment : UpdateAppointment, db: Session = Depends(get_db)):
    return crud.update_appointment(appointment_id, appointment , db)

@router.delete("/appointments/{appointment_id}" , response_model =AppointmentResponse)
def delete_appointment(appointment_id:int, db: Session = Depends(get_db)):
    return crud.delete_appointment( appointment_id , db)

