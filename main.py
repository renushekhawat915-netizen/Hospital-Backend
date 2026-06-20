from fastapi import FastAPI , HTTPException , Query
import json 
from database import Base, engine


from routers.patients_route import router as patients_router
from routers.doctors_route import router as doctors_router
from routers.appointments_route import router as appointments_router


Base.metadata.create_all(bind=engine)
app = FastAPI(title="Hospital Management Api")


def load_data():
    with open('patient.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

def load_data():
    with open('doctor.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

@app.get("/view")
def view():
    data = load_data()
    return data

app.include_router(patients_router)
app.include_router(doctors_router)
app.include_router(appointments_router)