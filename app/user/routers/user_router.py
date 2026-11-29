from fastapi import APIRouter
from app.user.models.user import UserModel
from sqlmodel import Session
from app.db.database import engine

user_router = APIRouter()


@user_router.post("/api/v1/signup")
def signup(u:UserModel):
    with Session(engine) as session:
        session.add(u)
        session.commit()
        session.refresh(u)
        return u

