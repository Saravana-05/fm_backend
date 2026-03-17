from sqlalchemy.orm import Session
from app.models import Profile


def get_profile_by_user(db: Session, user_id: str):
    return db.query(Profile).filter(Profile.user_id == user_id).first()


def create_profile(db: Session, user_id: str, profile_data):

    profile = Profile(
        user_id=user_id,
        headline=profile_data.headline,
        bio=profile_data.bio,
        location=profile_data.location,
        experience_years=profile_data.experience_years,
        profile_image=profile_data.profile_image,
        linkedin_url=profile_data.linkedin_url,
        portfolio_url=profile_data.portfolio_url
    )

    db.add(profile)
    db.commit()
    db.refresh(profile)

    return profile


def update_profile(db: Session, profile, profile_data):

    for field, value in profile_data.dict(exclude_unset=True).items():
        setattr(profile, field, value)

    db.commit()
    db.refresh(profile)

    return profile


def delete_profile(db: Session, profile):

    db.delete(profile)
    db.commit()