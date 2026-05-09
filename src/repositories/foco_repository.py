from sqlalchemy.orm import Session

from src.models.foco import Foco
from src.schemas.foco import FocoCreate, FocoUpdate

class FocoRepository:

  @staticmethod
  def create(db: Session, foco: FocoCreate) -> Foco:
    db_foco = Foco(**foco.model_dump())
    db.add(db_foco)
    db.commit()
    db.refresh(db_foco)
    return db_foco
  
  @staticmethod
  def get_all(db: Session, skip: int = 0, limit: int = 20) -> list[Foco]:
    return db.query(Foco).offset(skip).limit(limit).all()
  
  @staticmethod
  def get_by_id(db: Session, id: int) -> Foco | None:
    return db.query(Foco).filter(Foco.id == id).first()
  
  @staticmethod
  def update(db: Session, id: int, foco: FocoUpdate) -> Foco | None:
    db_foco = db.query(Foco).filter(Foco.id == id).first()
    if not db_foco:
      return None
    
    for key, value in foco.model_dump(exclude_unset=True).items():
      setattr(db_foco, key, value)
    db.commit()
    db.refresh(db_foco)
    return db_foco
  
  @staticmethod
  def delete(db: Session, id: int) -> bool:
    db_foco = db.query(Foco).filter(Foco.id == id).first()
    if not db_foco:
      return False
    db.delete(db_foco)
    db.commit()
    return True