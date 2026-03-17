from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schema.chat_schema import MessageCreate
from app.crud import chat_crud

router = APIRouter(tags=["Chat"])

@router.post("/chat/send-message")
def send_message(
    user_id: str,
    data: MessageCreate,
    db: Session = Depends(get_db)
):

    try:

        message = chat_crud.send_message(
            db,
            data.conversation_id,
            user_id,
            data.message
        )

        return {
            "message": "Message sent",
            "data": message
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Failed to send message"
        )

@router.get("/chat/messages/{conversation_id}")
def get_messages(
    conversation_id: str,
    db: Session = Depends(get_db)
):

    try:

        messages = chat_crud.get_messages(
            db,
            conversation_id
        )

        return {
            "messages": messages
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Failed to fetch messages"
        )

@router.get("/chat/conversations")
def get_conversations(
    user_id: str,
    db: Session = Depends(get_db)
):

    try:

        conversations = chat_crud.get_user_conversations(
            db,
            user_id
        )

        return {
            "conversations": conversations
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Failed to fetch conversations"
        )

@router.delete("/chat/message/{message_id}")
def delete_message(
    message_id: str,
    db: Session = Depends(get_db)
):

    try:

        msg = chat_crud.delete_message(
            db,
            message_id
        )

        if not msg:
            raise HTTPException(
                status_code=404,
                detail="Message not found"
            )

        return {
            "message": "Message deleted"
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Delete failed"
        )