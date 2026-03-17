from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schema.swipe_schema import SwipeCreate
from app.crud import swipe_crud

router = APIRouter(tags=["Matching"])

@router.get("/discover/smart")
def smart_discovery(user_id: str, db: Session = Depends(get_db)):

    try:

        current_user = get_user_profile(db, user_id)
        users = get_all_profiles(db)

        recommendations = []

        for u in users:

            if u.user_id == user_id:
                continue

            score = calculate_match_score(current_user, u)

            recommendations.append({
                "user": u,
                "score": score
            })

        recommendations.sort(key=lambda x: x["score"], reverse=True)

        return {
            "recommendations": recommendations[:20]
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Smart discovery failed"
        )



@router.post("/swipe")
def swipe_user(user_id: str, data: SwipeCreate, db: Session = Depends(get_db)):

    try:

        swipe = swipe_crud.create_swipe(
            db,
            user_id,
            data.target_user_id,
            data.action
        )

        match = None

        if data.action == "like":

            reverse = swipe_crud.check_mutual_like(
                db,
                user_id,
                data.target_user_id
            )

            if reverse:

                match = swipe_crud.create_match(
                    db,
                    user_id,
                    data.target_user_id
                )

        return {
            "message": "Swipe recorded",
            "match": True if match else False
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Swipe failed"
        )

@router.get("/matches")
def get_matches(user_id: str, db: Session = Depends(get_db)):

    try:

        matches = swipe_crud.get_user_matches(db, user_id)

        return {
            "matches": matches
        }

    except Exception:

        raise HTTPException(
            status_code=500,
            detail="Failed to fetch matches"
        )