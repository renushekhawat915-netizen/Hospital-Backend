from fastapi import FastAPI , HTTPException , Query
from database import Base, engine

from routers.patients_router import router as patients_router
from routers.doctors_router import router as doctors_router
from routers.appointments_router import router as appointments_router

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Hospital Management Api")



app.include_router(patients_router)
app.include_router(doctors_router)
app.include_router(appointments_router)