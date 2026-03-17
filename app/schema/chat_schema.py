from pydantic import BaseModel


class MessageCreate(BaseModel):
    conversation_id: str
    message: str


class ConversationCreate(BaseModel):
    user_id: str
    target_user_id: str