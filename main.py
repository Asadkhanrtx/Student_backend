from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal, engine
from . import models, schemas

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Kerala Public School Admission API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"status": "API Running"}

@app.post("/admissions")
def create_admission(data: schemas.AdmissionCreate, db: Session = Depends(get_db)):
    entry = models.Admission(**data.dict())
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return {"message": "Admission submitted successfully"}
