from fastapi import APIRouter,HTTPException
from app.user.models.user import UserModel
from sqlmodel import Session,select
from app.db.database import engine
from app.user.passlib.password_helper import password_encode,is_valid_password
from app.user.jwt.token_helper import create_access_token
from app.user.services.user_service import signup_service,login_service
user_router = APIRouter()


@user_router.post("/api/v1/signup")
def signup(u:UserModel):
    return signup_service(u)



@user_router.post("/api/v1/login")
def login(u:UserModel):
    return login_service(u)
