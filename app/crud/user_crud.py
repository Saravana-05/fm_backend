from sqlalchemy.orm import Session
from app import models
import uuid


def create_user(db: Session, email, password_hash, name):

    user = models.User(
        id=str(uuid.uuid4()),
        email=email,
        password_hash=password_hash,
        name=name
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user