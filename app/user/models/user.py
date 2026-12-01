from sqlmodel import SQLModel,Field
from pydantic import EmailStr
from app.core.core_model import CoreModel



class UserModel(SQLModel,CoreModel,table=True):
    email:EmailStr
    password:str
    is_active: bool | None = True
    is_superuser: bool | None = False
    is_vendor:bool | None = False
    is_user:bool | None = True
