from sqlalchemy.orm import Session
from app.models import Swipe, Match, Profile
from sqlalchemy import and_


def discover_users(db: Session, current_user_id: str):

    users = db.query(Profile).filter(
        Profile.user_id != current_user_id
    ).limit(20).all()

    return users


def create_swipe(db: Session, user_id: str, target_user_id: str, action: str):

    swipe = Swipe(
        user_id=user_id,
        target_user_id=target_user_id,
        action=action
    )

    db.add(swipe)
    db.commit()
    db.refresh(swipe)

    return swipe


def check_mutual_like(db: Session, user_id: str, target_user_id: str):

    reverse_swipe = db.query(Swipe).filter(
        and_(
            Swipe.user_id == target_user_id,
            Swipe.target_user_id == user_id,
            Swipe.action == "like"
        )
    ).first()

    return reverse_swipe


def create_match(db: Session, user1: str, user2: str):

    match = Match(
        user1_id=user1,
        user2_id=user2
    )

    db.add(match)
    db.commit()
    db.refresh(match)

    return match


def get_user_matches(db: Session, user_id: str):

    matches = db.query(Match).filter(
        (Match.user1_id == user_id) | (Match.user2_id == user_id)
    ).all()

    return matches