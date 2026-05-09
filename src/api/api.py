from fastapi import APIRouter
from src.api.routes import foco

api_router = APIRouter()
api_router.include_router(foco.router, prefix="/focos", tags=["focos"])
