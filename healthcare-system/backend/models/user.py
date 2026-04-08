from sqlalchemy import Column, Integer, String
from backend.database.base import Base
from sqlalchemy.orm import relationship
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)

        # Relationship
    appointments = relationship("Appointment", back_populates="user")