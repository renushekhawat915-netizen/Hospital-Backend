from sqlalchemy import Column , String , Integer , Float , ForeignKey
from sqlalchemy.orm import Relationship
from database import Base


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