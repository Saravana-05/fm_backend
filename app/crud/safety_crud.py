from sqlalchemy.orm import Session
from app.models import Block, Report, Notification, ProfileVerification
from datetime import datetime


def block_user(db: Session, user_id: str, target_user_id: str):

    block = Block(
        user_id=user_id,
        target_user_id=target_user_id
    )

    db.add(block)
    db.commit()
    db.refresh(block)

    return block


def get_blocked_users(db: Session, user_id: str):

    return db.query(Block).filter(
        Block.user_id == user_id
    ).all()


def report_user(db: Session, user_id: str, target_user_id: str, reason: str):

    report = Report(
        reporter_id=user_id,
        reported_user_id=target_user_id,
        reason=reason,
        created_at=datetime.utcnow()
    )

    db.add(report)
    db.commit()
    db.refresh(report)

    return report


def get_notifications(db: Session, user_id: str):

    return db.query(Notification).filter(
        Notification.user_id == user_id
    ).order_by(Notification.created_at.desc()).all()


def mark_notification_read(db: Session, notification_id: str):

    notification = db.query(Notification).filter(
        Notification.id == notification_id
    ).first()

    if notification:
        notification.is_read = True
        db.commit()

    return notification


def verify_profile(db: Session, user_id: str, document_url: str):

    verification = ProfileVerification(
        user_id=user_id,
        document_url=document_url,
        status="pending",
        created_at=datetime.utcnow()
    )

    db.add(verification)
    db.commit()
    db.refresh(verification)

    return verification