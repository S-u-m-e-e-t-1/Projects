from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.db import get_db
from backend.schemas.appointment_schema import AppointmentCreate
from backend.services.appointment_service import (
    create_appointment,
    get_user_appointments,
    get_doctor_appointments,
    update_status
)
from backend.auth.dependencies import get_current_user

router = APIRouter()


# 👤 Book Appointment (User Only)
@router.post("/")
def book_appointment(
    data: AppointmentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if current_user["role"] != "user":
        raise HTTPException(status_code=403, detail="Only users can book")

    appt = create_appointment(
        db,
        user_id=current_user.id,  # Use the user's ID
        doctor_id=data.doctor_id,
        time=data.appointment_time
    )

    return {"message": "Appointment booked", "id": appt.id}


# 👤 View My Appointments
@router.get("/my")
def my_appointments(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if current_user.role == "user":
        return get_user_appointments(db, current_user.id)

    return get_doctor_appointments(db, current_user.id)


# 👨‍⚕️ Approve/Reject
@router.put("/{appt_id}")
def change_status(
    appt_id: int,
    status: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if current_user["role"] != "doctor":
        raise HTTPException(status_code=403, detail="Doctor only")

    appt = update_status(db, appt_id, status)
    return {"message": f"Appointment {status}"}