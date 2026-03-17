from pydantic import BaseModel


class SwipeCreate(BaseModel):
    target_user_id: str
    action: str   # like / pass