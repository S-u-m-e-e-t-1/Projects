from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from backend.database.base import Base

class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    specialization = Column(String)

    # Relationship
    appointments = relationship("Appointment", back_populates="doctor")