from sqlmodel import SQLModel,Field
from pydantic import EmailStr
from datetime import datetime,timezone

class UserModel(SQLModel,table=True):
    id: int | None = Field(default=None, primary_key=True)
    email:EmailStr
    password:str
    is_active: bool | None = True
    is_superuser: bool | None = False
    is_vendor:bool | None = False
    is_user:bool | None = True
    created_at:datetime | None = Field(default=datetime.now(timezone.utc))
    updated_at:datetime | None = Field(default=datetime.now(timezone.utc))