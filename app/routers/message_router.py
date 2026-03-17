from fastapi import APIRouter

router = APIRouter(prefix="/messages", tags=["Messages"])


@router.post("/")
def send_message(match_id: str, sender_id: str, message: str):

    return {
        "match_id": match_id,
        "sender": sender_id,
        "message": message
    }