from fastapi import FastAPI
from app.db.database import create_db_and_tables
from app.user.routers.user_router import user_router
from app.category.routers.category_router import category_router

app = FastAPI()



@app.on_event("startup")
def automatic_call():
    create_db_and_tables()




@app.get("/")
def read_root():
    print("read root")
    return {"Hello": "World"}



app.include_router(user_router)
app.include_router(category_router)