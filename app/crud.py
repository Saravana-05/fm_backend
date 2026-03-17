from sqlalchemy.orm import Session
from app import models
from app.auth import hash_password


def create_user(db: Session, email: str, password: str, name: str):

    user = models.User(
        email=email,
        password_hash=hash_password(password),
        name=name
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user