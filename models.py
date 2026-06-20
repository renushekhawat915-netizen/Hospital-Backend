from sqlalchemy import Column , String , Integer , Float , ForeignKey
from sqlalchemy.orm import Relationship
from database import Base

class Patient(Base):
         __tablename__ = "patients"

         id = Column(Integer , primary_key = True , index = True)
         name = Column(String)
         age = Column(Integer)
         gender = Column(String)
         city = Column(String)
         weight = Column(Float)
         height = Column(Float)
         bmi = Column(Float)

         appointments = Relationship(
            "Appointment",
            back_populates = "patient"
         )

class Doctor(Base):
        __tablename__ = "doctors"

        id = Column(Integer , primary_key = True , index = True)
        name  = Column(String)
        specialization = Column(String)
        experinces = Column(Integer)

        appointments = Relationship(
            "Appointment",
            back_populates = "doctor"
        )

class Appointment(Base):
         __tablename__ = "appointments"

         id = Column(Integer , primary_key = True , index = True)

         patient_id = Column(Integer , ForeignKey("patients.id"))

         doctor_id = Column(Integer , ForeignKey("doctors.id"))
         
         date = Column(String)
         status = Column(String)

         patient = Relationship(
            "Patient" ,
            back_populates = "appointments"
         )

         doctor = Relationship(
            "Doctor" ,
            back_populates = "appointments"
         )