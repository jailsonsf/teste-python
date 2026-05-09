from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from src.api.api import api_router
from src.database.db import engine, Base, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(api_router, prefix="/api")
