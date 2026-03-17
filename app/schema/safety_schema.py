from pydantic import BaseModel


class BlockUserCreate(BaseModel):
    target_user_id: str


class ReportUserCreate(BaseModel):
    target_user_id: str
    reason: str


class NotificationRead(BaseModel):
    notification_id: str


class VerifyProfileCreate(BaseModel):
    document_url: str