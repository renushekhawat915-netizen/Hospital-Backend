from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.doctor_model import Doctor
from models.patient_model import Patient
from models.appointment_model import Appointment
from schemas.appointments_schema import AppointmentCreate ,AppointmentResponse , UpdateAppointment


def create_appointment( appointment:AppointmentCreate , db:Session):
    patient =  db.query(Patient).filter(Patient.id == appointment.patient_id).first()
    if not patient:
        raise HTTPException(status_code=404,
         detail="Patient does not exist")
        
    doctor =  db.query(Doctor).filter(Doctor.id == appointment.doctor_id).first()
    if not doctor:
        raise HTTPException(status_code=404,
         detail="Doctor does not exist")
        
    
    db_appointment = Appointment(
        patient_id=appointment.patient_id,
        doctor_id=appointment.doctor_id,
        date = appointment.date,
        status = appointment.status
    )

    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)
    return db_appointment

def get_appointments(db:Session):
    return db.query(Appointment).all()


def get_appointment(appointment_id:int , db:Session):
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()

    if not appointment:
        raise HTTPException(
            status_code = 404,
            detail = "Appointment not exist"
        )
    return appointment

def update_appointment( appointment_id:int , update_data:UpdateAppointment , db:Session ):
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()
    
    if not appointment:
        raise HTTPException(
            status_code = 404,
            detail = "Appointment not exist"
        )

    appointment.status = update_data.status

    db.commit()
    db.refresh(appointment)
    return appointment

def delete_appointment( appointment_id:int , db:Session ):
    appointment = db.query(Appointment).filter(Appointment.id == appointment_id).first()

    if not appointment:
        raise HTTPException(
            status_code = 404,
            detail = "Appointment not exist"
        )

    db.delete(appointment)
    db.commit()
   
    return {
        "message" : "Appointment is delete"
    }