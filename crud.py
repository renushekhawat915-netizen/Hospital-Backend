from fastapi import HTTPException
from models import Patient , Doctor ,Appointment


def create_patient(db, patient):
    existing_patient = db.query(Patient).filter(Patient.name == patient.name).first()
    if existing_patient:
        raise HTTPException(status_code=400, detail="The patient already exists")

    db_patient = Patient(
        name=patient.name,
        age=patient.age,
        city=patient.city,
        weight=patient.weight,
        height=patient.height,
        bmi=patient.bmi
    )

    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient


def get_patient(db, patient_id):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient


def get_patients(db):
    return db.query(Patient).all()

def update_patient(db, patient_id, update_data):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    patient.name = update_data.name
    patient.age = update_data.age
    patient.city = update_data.city
    patient.weight = update_data.weight
    patient.height = update_data.height
    patient.bmi = update_data.bmi

    db.commit()
    db.refresh(patient)
    return patient

def delete_patient(db , patient_id):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
      
    if not patient:
        raise HTTPException(status_code=404,
         detail="Patient is not found")
    
    db.delete(patient)
    db.commit()

    return{
        "message": "Patient is delete"
    }


def create_doctor(db , doctor):
    existing_doctor =  db.query(Doctor).filter(Doctor.name == doctor_name).first()

    if existing_doctor:
        raise HTTPException(
            status_code = 404,
            detail = "The doctor is already exist"
        )
     
    db_doctor =  Doctor(
        name =  doctor.name,
        specialization = doctor.specialization,
        experinces = doctor.experinces
    )
    
    db.add(db_doctor)
    db.commit() 
    db.refresh(db_doctor)

    return db_doctor


def get_doctors(db ):
    return db.query(Doctor).all()

def get_doctor(db , doctor_id):
    doctor =   db.query(Doctor).filter(Doctor.id == doctor_id).first()

    if not doctor:
        raise HTTPException(
            status_code = 404,
            detail= "Doctor not exist"
        )
    
    return doctor

def update_doctor(db , doctor_id , update_data):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    
    if not doctor:
        raise HTTPException (
            status_code = 404,
            detail = "the doctor is not exist"
        )
    doctor.name = update_data.name 
    doctor.specialization = update_data.specialization
    doctor.experinces = update_data.experinces

    db.commit()
    db.refresh(doctor)
    return doctor


def delete_doctor(db , doctor_id):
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



def create_appointment(db , appointment):
    Patient =  db.query(Patient).filter(Patient.id ==Appointment.Patient_id).first()
    if Patient:
        raise HTTPException(status_code=400,
         detail="Patient already exists")
        
    Doctor=  db.query(Doctor).filter(Doctor.id ==Appointment.Doctor_id).first()
    if Doctor:
        raise HTTPException(status_code=400,
         detail="Doctor already exists")
        
    
    db_appointment = Appointment(
        id = appointment.id,
        patient_id=appointment.patient_id,
        doctor_id=appointment.doctor_id,
        date = appointment.date,
        status = appointment.status
    )

    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)
    return db_appointment

def get_appointments(db):
    return db.query(Appointment).all()


def get_appointment(db , appointment_id):
    appointment = db.query(Appointment).filter(Appointment.id == appointment.id).first()

    if not appointment:
        raise HTTPException(
            status_code = 404,
            detail = "Appointment not exist"
        )
    return appointment

def update_appointment(db , appointment_id , update_data):
    appointment = db.query(Appointment).filter(Appointment.id == appointment.id).first()
    
    if not appointment:
        raise HTTPException(
            status_code = 404,
            detail = "Appointment not exist"
        )
    appointment.id  = update_data.id
    appointment.patient_id = update_data.patient_id
    appointment.doctor_id = update_data.doctor_id
    appointment.date = update_data.date
    appointment.status = update_data.status

    db.commit()
    db.refresh(appointment)
    return appointment

def delete_appointment(db , appointment_id):
    appointment = db.query(Appointment).filter(Appointment.id == appointment.id).first()

    if not appointment:
        raise HTTPException(
            status_code = 404,
            detail = "Appointment not exist"
        )

    db.delete(appointment)
    db.commit()
    db.refresh(appointment)
    return {
        "message" : "Appointment is delete"
    }