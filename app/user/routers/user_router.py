from fastapi import APIRouter,HTTPException,Depends
from app.user.models.user import UserModel
from sqlmodel import Session,select
from app.db.database import engine
from app.user.passlib.password_helper import password_encode,is_valid_password
from app.user.jwt.token_helper import create_access_token
from app.user.services.user_service import signup_service,login_service
from app.db.database import get_db
from fastapi.security import OAuth2PasswordRequestForm
user_router = APIRouter()


@user_router.post("/api/v1/signup")
def signup(u:UserModel,session:Session=Depends(get_db)):
    return signup_service(u,session)



@user_router.post("/api/v1/login")
def login(
    data: OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_db),
):

    user=UserModel(email=data.username, password=data.password)
    return login_service(
        user,
        session=session,
    )
