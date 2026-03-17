from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.crud import skill_crud
from app.schema.skill_schema import SkillCreate, UserSkillCreate

router = APIRouter(prefix="/skills", tags=["Skills"])

@router.get("/")
def get_skills(db: Session = Depends(get_db)):

    try:

        skills = skill_crud.get_all_skills(db)

        return skills

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Failed to fetch skills"
        )

@router.post("/")
def create_skill(skill: SkillCreate, db: Session = Depends(get_db)):

    try:

        new_skill = skill_crud.create_skill(db, skill.name)

        return {
            "message": "Skill created",
            "skill_id": new_skill.id
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Skill creation failed"
        )

@router.post("/add-skill")
def add_skill_to_user(user_id: str, data: UserSkillCreate, db: Session = Depends(get_db)):

    try:

        skill = skill_crud.add_user_skill(
            db,
            user_id,
            data.skill_id,
            data.level
        )

        return {
            "message": "Skill added to user",
            "skill_id": skill.skill_id
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Failed to add skill"
        )

@router.get("/profile/skills/{user_id}")
def get_user_skills(user_id: str, db: Session = Depends(get_db)):

    skills = skill_crud.get_user_skills(db, user_id)

    if not skills:

        return {"message": "No skills found"}

    return skills

@router.delete("/remove-skill")
def remove_skill(user_id: str, skill_id: int, db: Session = Depends(get_db)):

    try:

        skill_crud.remove_user_skill(db, user_id, skill_id)

        return {"message": "Skill removed"}

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Failed to remove skill"
        )