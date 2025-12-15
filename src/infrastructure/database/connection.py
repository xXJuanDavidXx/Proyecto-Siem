from sqlmodel import create_engine, Session
from fastapi import Depends
from typing import Annotated

url = "mysql+pymysql://root:@localhost:3306/hids"

engine = create_engine(url)

def get_session():
    with Session(engine) as session:
        yield session




db_session = Annotated[Session, Depends(get_session)]