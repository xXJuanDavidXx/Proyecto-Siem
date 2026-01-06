from sqlmodel import SQLModel,create_engine, Session
from fastapi import FastAPI, Depends
from typing import Annotated

url = "mysql+pymysql://root:@localhost:3306/hids"

engine = create_engine(url)

def get_session():
    with Session(engine) as session:
        yield session


def create_tables(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield
    


db_session = Annotated[Session, Depends(get_session)]