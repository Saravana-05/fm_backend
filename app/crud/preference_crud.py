from sqlalchemy.orm import Session
from app.models import (
    Industry,
    UserIndustry,
    Role,
    DesiredRole,
    CommitmentLevel,
    UserCommitment,
    WorkStyle,
    UserWorkStyle,
    FundingType,
    UserFundingPreference
)


# INDUSTRIES

def get_industries(db: Session):
    return db.query(Industry).all()


def add_user_industry(db: Session, user_id: str, industry_id: int):

    industry = UserIndustry(
        user_id=user_id,
        industry_id=industry_id
    )

    db.add(industry)
    db.commit()
    db.refresh(industry)

    return industry


def get_user_industries(db: Session, user_id: str):

    return db.query(UserIndustry).filter(
        UserIndustry.user_id == user_id
    ).all()


# ROLES

def get_roles(db: Session):
    return db.query(Role).all()


def add_desired_role(db: Session, user_id: str, role_id: int):

    role = DesiredRole(
        user_id=user_id,
        role_id=role_id
    )

    db.add(role)
    db.commit()
    db.refresh(role)

    return role


# COMMITMENT

def get_commitment_levels(db: Session):
    return db.query(CommitmentLevel).all()


def set_user_commitment(db: Session, user_id: str, commitment_id: int):

    commitment = UserCommitment(
        user_id=user_id,
        commitment_id=commitment_id
    )

    db.add(commitment)
    db.commit()
    db.refresh(commitment)

    return commitment


# WORK STYLE

def get_work_styles(db: Session):
    return db.query(WorkStyle).all()


def set_work_style(db: Session, user_id: str, work_style_id: int):

    style = UserWorkStyle(
        user_id=user_id,
        work_style_id=work_style_id
    )

    db.add(style)
    db.commit()
    db.refresh(style)

    return style


# FUNDING

def get_funding_types(db: Session):
    return db.query(FundingType).all()


def set_funding(db: Session, user_id: str, funding_id: int):

    funding = UserFundingPreference(
        user_id=user_id,
        funding_id=funding_id
    )

    db.add(funding)
    db.commit()
    db.refresh(funding)

    return funding