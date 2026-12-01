from sqlmodel import Field, SQLModel, create_engine
from app.core.core_model import CoreModel

class CategoryModel(SQLModel,CoreModel, table=True):
    name:str
    description:str|None




