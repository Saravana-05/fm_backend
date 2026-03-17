from sqlalchemy.orm import Session
from app.models import Skill, UserSkill


def get_all_skills(db: Session):
    return db.query(Skill).all()


def create_skill(db: Session, skill_name: str):

    skill = Skill(name=skill_name)

    db.add(skill)
    db.commit()
    db.refresh(skill)

    return skill


def add_user_skill(db: Session, user_id: str, skill_id: int, level: int):

    user_skill = UserSkill(
        user_id=user_id,
        skill_id=skill_id,
        level=level
    )

    db.add(user_skill)
    db.commit()
    db.refresh(user_skill)

    return user_skill


def get_user_skills(db: Session, user_id: str):

    return db.query(UserSkill).filter(
        UserSkill.user_id == user_id
    ).all()


def remove_user_skill(db: Session, user_id: str, skill_id: int):

    skill = db.query(UserSkill).filter(
        UserSkill.user_id == user_id,
        UserSkill.skill_id == skill_id
    ).first()

    if skill:
        db.delete(skill)
        db.commit()