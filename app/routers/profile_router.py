from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Profile
from app.schema.profile_schema import ProfileCreate, ProfileUpdate
from app.crud import profile_crud

router = APIRouter(prefix="/profile", tags=["Profile"])

@router.post("/create")
def create_profile(user_id: str, profile: ProfileCreate, db: Session = Depends(get_db)):

    existing_profile = profile_crud.get_profile_by_user(db, user_id)

    if existing_profile:
        raise HTTPException(
            status_code=400,
            detail="Profile already exists"
        )

    try:

        new_profile = profile_crud.create_profile(db, user_id, profile)

        return {
            "message": "Profile created successfully",
            "profile_id": new_profile.id
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Failed to create profile"
        )

@router.get("/{user_id}")
def get_profile(user_id: str, db: Session = Depends(get_db)):

    profile = profile_crud.get_profile_by_user(db, user_id)

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    return profile

@router.put("/update")
def update_profile(user_id: str, profile: ProfileUpdate, db: Session = Depends(get_db)):

    existing_profile = profile_crud.get_profile_by_user(db, user_id)

    if not existing_profile:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    try:

        updated_profile = profile_crud.update_profile(db, existing_profile, profile)

        return {
            "message": "Profile updated successfully",
            "profile": updated_profile
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Profile update failed"
        )

@router.delete("/delete")
def delete_profile(user_id: str, db: Session = Depends(get_db)):

    profile = profile_crud.get_profile_by_user(db, user_id)

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    try:

        profile_crud.delete_profile(db, profile)

        return {"message": "Profile deleted"}

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Profile deletion failed"
        )

@router.get("/search/founders")
def search_founders(
    skill: str = None,
    industry: str = None,
    location: str = None,
    role: str = None,
    db: Session = Depends(get_db)
):

    query = db.query(Profile)

    if skill:
        query = query.filter(Profile.skills.contains(skill))

    if industry:
        query = query.filter(Profile.industry == industry)

    if location:
        query = query.filter(Profile.location == location)

    if role:
        query = query.filter(Profile.role == role)

    users = query.all()

    return {"results": users}