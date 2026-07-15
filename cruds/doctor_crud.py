from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.doctor_model import Doctor
from schemas.doctors_schema import DoctorCreate ,DoctorResponse ,UpdateDoctor

def create_doctor( doctor:DoctorCreate , db:Session ):
    existing_doctor =  db.query(Doctor).filter(Doctor.name == doctor.name).first()

    if existing_doctor:
        raise HTTPException(
            status_code = 400,
            detail = "The doctor is already exist"
        )
     
    db_doctor =  Doctor(
        name =  doctor.name,
        specialization = doctor.specialization,
        experiences = doctor.experiences
    )
    
    db.add(db_doctor)
    db.commit() 
    db.refresh(db_doctor)

    return db_doctor


def get_doctors(db:Session ):
    return db.query(Doctor).all()

def get_doctor( doctor_id:int ,db:Session ):
    doctor =   db.query(Doctor).filter(Doctor.id == doctor_id).first()

    if not doctor:
        raise HTTPException(
            status_code = 404,
            detail= "Doctor not exist"
        )
    
    return doctor

def update_doctor( doctor_id:int , update_data:UpdateDoctor , db:Session ):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    
    if not doctor:
        raise HTTPException (
            status_code = 404,
            detail = "the doctor is not exist"
        )
    doctor.name = update_data.name 
    doctor.specialization = update_data.specialization
    doctor.experiences = update_data.experiences

    db.commit()
    db.refresh(doctor)
    return doctor


def delete_doctor(doctor_id:int , db:Session ):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
     
    if not doctor:
        raise HTTPException(
            status_code = 404,
            detail = "the doctor is not exist"
        )
    
    db.delete(doctor)
    db.commit()

    return {
        "message" : "Doctor is delete"
    }
