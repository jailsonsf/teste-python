from fastapi import APIRouter
from src.api.routes import foco, diagnostico

api_router = APIRouter()
api_router.include_router(foco.router, prefix="/focos", tags=["focos"])
api_router.include_router(diagnostico.router, prefix="/diagnosticos", tags=["diagnosticos"])
