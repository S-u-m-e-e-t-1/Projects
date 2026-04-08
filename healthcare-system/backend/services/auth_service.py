from sqlalchemy.orm import Session
from backend.models.user import User
from backend.auth.password_hash import hash_password, verify_password

def create_user(db: Session, username: str, password: str):
    hashed_pwd = hash_password(password)
    user = User(username=username, password=hashed_pwd)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def authenticate_user(db: Session, username: str, password: str):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        return None
    if not verify_password(password, user.password):
        return None
    return user