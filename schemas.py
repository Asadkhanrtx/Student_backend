from pydantic import BaseModel
from datetime import date

class AdmissionCreate(BaseModel):
    student_name: str
    dob: date
    gender: str
    father_name: str
    mother_name: str
    contact: str
    address: str
    medical_notes: str | None = None
    transport_required: bool
