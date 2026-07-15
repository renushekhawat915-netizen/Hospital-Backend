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