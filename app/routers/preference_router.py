from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.crud import preference_crud
from app.schema.preference_schema import (
    IndustryCreate,
    RoleCreate,
    CommitmentCreate,
    WorkStyleCreate,
    FundingCreate
)

router = APIRouter(tags=["Preferences"])

@router.get("/industries")
def get_industries(db: Session = Depends(get_db)):

    try:
        return preference_crud.get_industries(db)

    except Exception:
        raise HTTPException(500, "Failed to fetch industries")

@router.post("/profile/add-industry")
def add_industry(user_id: str, data: IndustryCreate, db: Session = Depends(get_db)):

    try:

        industry = preference_crud.add_user_industry(
            db,
            user_id,
            data.industry_id
        )

        return {"message": "Industry added", "id": industry.id}

    except Exception:

        raise HTTPException(500, "Failed to add industry")

@router.get("/roles")
def get_roles(db: Session = Depends(get_db)):

    try:
        return preference_crud.get_roles(db)

    except Exception:
        raise HTTPException(500, "Failed to fetch roles")

@router.post("/profile/add-desired-role")
def add_role(user_id: str, data: RoleCreate, db: Session = Depends(get_db)):

    try:

        role = preference_crud.add_desired_role(
            db,
            user_id,
            data.role_id
        )

        return {"message": "Desired role added"}

    except Exception:

        raise HTTPException(500, "Failed to add role")

@router.get("/commitment-levels")
def get_commitments(db: Session = Depends(get_db)):

    return preference_crud.get_commitment_levels(db)

@router.post("/profile/set-commitment")
def set_commitment(user_id: str, data: CommitmentCreate, db: Session = Depends(get_db)):

    try:

        preference_crud.set_user_commitment(
            db,
            user_id,
            data.commitment_id
        )

        return {"message": "Commitment level set"}

    except Exception:

        raise HTTPException(500, "Failed to set commitment")

@router.get("/work-styles")
def get_styles(db: Session = Depends(get_db)):

    return preference_crud.get_work_styles(db)

@router.post("/profile/set-work-style")
def set_style(user_id: str, data: WorkStyleCreate, db: Session = Depends(get_db)):

    try:

        preference_crud.set_work_style(
            db,
            user_id,
            data.work_style_id
        )

        return {"message": "Work style set"}

    except Exception:

        raise HTTPException(500, "Failed to set work style")

@router.get("/funding-types")
def get_funding(db: Session = Depends(get_db)):

    return preference_crud.get_funding_types(db)

@router.post("/profile/set-funding")
def set_funding(user_id: str, data: FundingCreate, db: Session = Depends(get_db)):

    try:

        preference_crud.set_funding(
            db,
            user_id,
            data.funding_id
        )

        return {"message": "Funding preference set"}

    except Exception:

        raise HTTPException(500, "Failed to set funding")