from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schema.safety_schema import (
    BlockUserCreate,
    ReportUserCreate,
    NotificationRead,
    VerifyProfileCreate
)
from app.crud import safety_crud

router = APIRouter(tags=["Safety"])

@router.post("/block-user")
def block_user(user_id: str, data: BlockUserCreate, db: Session = Depends(get_db)):

    try:

        block = safety_crud.block_user(
            db,
            user_id,
            data.target_user_id
        )

        return {
            "message": "User blocked",
            "data": block
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to block user"
        )

@router.get("/blocked-users")
def get_blocked_users(user_id: str, db: Session = Depends(get_db)):

    try:

        users = safety_crud.get_blocked_users(
            db,
            user_id
        )

        return {
            "blocked_users": users
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Failed to fetch blocked users"
        )

@router.post("/report-user")
def report_user(user_id: str, data: ReportUserCreate, db: Session = Depends(get_db)):

    try:

        report = safety_crud.report_user(
            db,
            user_id,
            data.target_user_id,
            data.reason
        )

        return {
            "message": "User reported",
            "data": report
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Report failed"
        )

@router.get("/notifications")
def get_notifications(user_id: str, db: Session = Depends(get_db)):

    try:

        notifications = safety_crud.get_notifications(
            db,
            user_id
        )

        return {
            "notifications": notifications
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Failed to fetch notifications"
        )

@router.post("/notifications/read")
def mark_read(data: NotificationRead, db: Session = Depends(get_db)):

    try:

        notification = safety_crud.mark_notification_read(
            db,
            data.notification_id
        )

        return {
            "message": "Notification marked as read"
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Failed to update notification"
        )

@router.post("/verify-profile")
def verify_profile(user_id: str, data: VerifyProfileCreate, db: Session = Depends(get_db)):

    try:

        verification = safety_crud.verify_profile(
            db,
            user_id,
            data.document_url
        )

        return {
            "message": "Verification submitted",
            "data": verification
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Verification failed"
        )