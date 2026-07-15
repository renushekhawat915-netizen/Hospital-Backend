from sqlalchemy import Column , String , Integer , Float , ForeignKey
from sqlalchemy.orm import Relationship
from database import Base

class Doctor(Base):
        __tablename__ = "doctors"

        id = Column(Integer , primary_key = True , index = True)
        name  = Column(String)
        specialization = Column(String)
        experiences = Column(Integer)

        appointments = Relationship(
            "Appointment",
            back_populates = "doctor"
        )