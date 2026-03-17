from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.crud import user_crud
from app.utils.hash import hash_password, verify_password
from app.utils.jwt_handler import create_token

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register")
def register(email: str, password: str, name: str, db: Session = Depends(get_db)):

    existing = user_crud.get_user_by_email(db, email)

    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")

    hashed = hash_password(password)

    user = user_crud.create_user(db, email, hashed, name)

    return user


@router.post("/login")
def login(email: str, password: str, db: Session = Depends(get_db)):

    user = user_crud.get_user_by_email(db, email)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if not verify_password(password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid password")

    token = create_token(user.id)

    return {"access_token": token}