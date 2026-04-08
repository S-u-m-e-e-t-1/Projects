from fastapi import APIRouter, Depends
from backend.auth.dependencies import require_doctor
from backend.auth.dependencies import get_current_user
router = APIRouter()

@router.get("/dashboard")
def dashboard(current_user=Depends(require_doctor)):
    return {
        "message": "Doctor dashboard",
        "doctor": current_user
    }
@router.get("/appointments")
def get_appointments(current_user=Depends(get_current_user)):
    return {"user": current_user}