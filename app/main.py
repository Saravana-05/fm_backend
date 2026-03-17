from fastapi import FastAPI
from app.database import engine
from app import models
from app.routers import auth_router, user_router, profile_router, skill_router, swipe_router, safety_router, preference_router, chat_router

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Cofounder Matching API")

app.include_router(auth_router.router)
app.include_router(user_router.router)
app.include_router(profile_router.router)
app.include_router(skill_router.router)
app.include_router(preference_router.router)
app.include_router(swipe_router.router)
app.include_router(chat_router.router)
app.include_router(safety_router.router)

@app.get("/")
def home():
    return {"message": "Cofounder API Running"}