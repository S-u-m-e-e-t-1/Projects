from backend.models.appointment import Appointment

def create_appointment(db, user_id, doctor_id, time):
    appt = Appointment(
        user_id=user_id,
        doctor_id=doctor_id,
        appointment_time=time
    )
    db.add(appt)
    db.commit()
    db.refresh(appt)
    return appt


def get_user_appointments(db, user_id):
    return db.query(Appointment).filter(Appointment.user_id == user_id).all()


def get_doctor_appointments(db, doctor_id):
    return db.query(Appointment).filter(Appointment.doctor_id == doctor_id).all()


def update_status(db, appt_id, status):
    appt = db.query(Appointment).filter(Appointment.id == appt_id).first()
    appt.status = status
    db.commit()
    return appt