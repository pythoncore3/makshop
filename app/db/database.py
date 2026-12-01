from dotenv import load_dotenv

from sqlmodel import create_engine,Session,SQLModel
import os


load_dotenv()


DATABASE_URL=os.getenv("DB_URL")


if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL=DATABASE_URL.replace("postgres://","postgresql+psycopg2://",1)



engine = create_engine(DATABASE_URL,echo=True)



def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_db():
    with Session(engine) as session:
        yield session

