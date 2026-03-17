from sqlalchemy.orm import Session
from app.models import Conversation, Message
from datetime import datetime


def create_conversation(db: Session, user1: str, user2: str):

    conversation = Conversation(
        user1_id=user1,
        user2_id=user2,
        created_at=datetime.utcnow()
    )

    db.add(conversation)
    db.commit()
    db.refresh(conversation)

    return conversation


def get_user_conversations(db: Session, user_id: str):

    return db.query(Conversation).filter(
        (Conversation.user1_id == user_id) |
        (Conversation.user2_id == user_id)
    ).all()


def send_message(db: Session, conversation_id: str, sender_id: str, message: str):

    msg = Message(
        conversation_id=conversation_id,
        sender_id=sender_id,
        message=message,
        created_at=datetime.utcnow()
    )

    db.add(msg)
    db.commit()
    db.refresh(msg)

    return msg


def get_messages(db: Session, conversation_id: str):

    return db.query(Message).filter(
        Message.conversation_id == conversation_id
    ).order_by(Message.created_at.asc()).all()


def delete_message(db: Session, message_id: str):

    msg = db.query(Message).filter(
        Message.id == message_id
    ).first()

    if msg:
        db.delete(msg)
        db.commit()

    return msg