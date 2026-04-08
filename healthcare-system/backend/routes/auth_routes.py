from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.database.db import get_db
from backend.schemas.user_schema import UserCreate
from backend.services.auth_service import create_user, authenticate_user
from backend.auth.jwt_handler import create_access_token

router = APIRouter()


@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    new_user = create_user(db, user.username, user.password, user.role)

    return {
        "message": "User registered",
        "role": new_user.role
    }


@router.post("/login")
def login(user: UserCreate, db: Session = Depends(get_db)):
    db_user = authenticate_user(db, user.username, user.password)

    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({
        "sub": db_user.username,
        "role": db_user.role    
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }