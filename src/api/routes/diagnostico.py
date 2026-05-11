from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from src.schemas.diagnostico import DiagnosticoResponse
from src.services.diagnostico_service import DiagnosticoService
from src.database.db import get_db

router = APIRouter()

@router.get("/", response_model=DiagnosticoResponse)
def read_diagnostico(db: Session = Depends(get_db)):
  diagnosticos = DiagnosticoService.diagnostico(db)
  return diagnosticos
