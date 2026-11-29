from fastapi import APIRouter,HTTPException
from app.user.models.user import UserModel
from sqlmodel import Session,select
from app.db.database import engine
from app.user.passlib.password_helper import password_encode,is_valid_password
from app.user.jwt.token_helper import create_access_token






def signup_service(u:UserModel):
    with Session(engine) as session:
        if not u.email.__contains__("@"):
            raise HTTPException(status_code=400, detail="Invalid Email address")

        encoded_password=password_encode(u.password)
        new_user = UserModel(
            email=u.email,
            password=encoded_password
        )

        session.add(new_user)
        session.commit()
        session.refresh(new_user)
        return new_user




def login_service(u:UserModel):
    with Session(engine) as session:

        user = session.exec(
            select(UserModel).where(UserModel.email == u.email)
        ).first()


        if not user:
            raise HTTPException(status_code=400, detail="Invalid Email address")


        is_valid=is_valid_password(u.password,user.password)
        if not is_valid:
            raise HTTPException(status_code=400, detail="Invalid Password")


        access_token = create_access_token(user.email)

        return {"access_token": access_token,"token_type":"bearer"}
