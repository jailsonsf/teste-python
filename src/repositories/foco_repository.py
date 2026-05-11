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
  def get_all(db: Session) -> list[Foco]:
    return db.query(Foco).all()
  
  @staticmethod
  def get_by_id(db: Session, id: int) -> Foco | None:
    return db.query(Foco).filter(Foco.id == id).first()
