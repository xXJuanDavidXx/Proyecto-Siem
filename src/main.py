from fastapi import FastAPI
from infrastructure.database.connection import create_tables


app = FastAPI(lifespan=create_tables)   

