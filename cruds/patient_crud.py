from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.patient_model import Patient
from schemas.patients_schema import PatientCreate , PatientResponse , UpdatePatient


def create_patient( patient:PatientCreate , db:Session ):

    db_patient = Patient(
        name=patient.name,
        age=patient.age,
        city=patient.city,
        weight=patient.weight,
        height=patient.height,
        bmi = patient.weight / (patient.height ** 2)
    )

    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient


def get_patient( patient_id:int , db:Session ):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient


def get_patients(db:Session):
    return db.query(Patient).all()

def update_patient( patient_id :int, update_data:UpdatePatient , db:Session ):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    patient.name = update_data.name
    patient.age = update_data.age
    patient.city = update_data.city
    patient.weight = update_data.weight
    patient.height = update_data.height
    patient.bmi = update_data.weight / (update_data.height ** 2)

    db.commit()
    db.refresh(patient)
    return patient

def delete_patient( patient_id:int , db:Session ):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
      
    if not patient:
        raise HTTPException(status_code=404,
         detail="Patient is not found")
    
    db.delete(patient)
    db.commit()

    return{     "message": "Patient is delete"}
