from sqlalchemy import Column, Integer, String, Boolean, Date, Text
from .database import Base

class Admission(Base):
    __tablename__ = "admissions"

    id = Column(Integer, primary_key=True, index=True)
    student_name = Column(String(100))
    dob = Column(Date)
    gender = Column(String(10))
    father_name = Column(String(100))
    mother_name = Column(String(100))
    contact = Column(String(15))
    address = Column(Text)
    medical_notes = Column(Text)
    transport_required = Column(Boolean)
