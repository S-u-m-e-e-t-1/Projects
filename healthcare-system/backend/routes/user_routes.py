 

from fastapi import APIRouter, Depends
from backend.auth.dependencies import require_user
from backend.auth.dependencies import get_current_user
router = APIRouter()

@router.get("/profile")
def get_profile(current_user=Depends(require_user)):
    return {
        "message": "User profile",
        "user": current_user
    }
@router.get("/appointments")
def get_appointments(current_user=Depends(get_current_user)):
    return {"user": current_user}

@router.get("/")
def get_users():
    return {"message": "List of users"}