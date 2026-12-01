from fastapi import APIRouter,Depends,HTTPException,status
from app.category.models.category_model import CategoryModel
from sqlmodel import Session,select
from app.db.database import get_db
from app.user.models.user import UserModel
from app.core.user_checker import require_admin


category_router = APIRouter()


@category_router.post("/api/v1/categories")
def post_category(data:CategoryModel,session:Session=Depends(get_db,),admin:UserModel=Depends(require_admin)):
    session.add(data)
    session.commit()
    session.refresh(data)
    return data




