from sqlalchemy import Column, Integer, ForeignKey, DateTime, String
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from backend.database.base import Base

class Appointment(Base):
    __tablename__ = "appointments"

    # ✅ PRIMARY KEY (REQUIRED)
    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"))
    doctor_id = Column(Integer, ForeignKey("doctors.id"))

    appointment_time = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    status = Column(String, default="pending")

    # relationships (optional for now)
    user = relationship("User")
    doctor = relationship("Doctor")