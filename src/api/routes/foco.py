from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from src.schemas.foco import FocoCreate, FocoResponse
from src.repositories.foco_repository import FocoRepository as repository
from src.database.db import get_db

router = APIRouter()

@router.post("/", response_model=FocoResponse)
def create_foco(foco: FocoCreate, db: Session = Depends(get_db)):
  return repository.create(db=db, foco=foco)

@router.get("/", response_model=List[FocoResponse])
def read_focos(db: Session = Depends(get_db)):
  focos = repository.get_all(db=db)
  return focos

@router.get("/{id}", response_model=FocoResponse)
def read_foco(id: int, db: Session = Depends(get_db)):
  foco = repository.get_by_id(db=db, id=id)
  if not foco:
    raise HTTPException(status_code=404, detail="Foco não encontrado")
  return foco
