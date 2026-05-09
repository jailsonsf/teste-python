from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class FocoBase(BaseModel):
  nivel_foco: int = Field(..., description="Nível de foco de 1 a 5")
  tempo_minutos: int = Field(..., gt=0)
  comentario: str
  titulo: Optional[str] = None

class FocoCreate(FocoBase):
  pass

class FocoUpdate(BaseModel):
  id: int
  nivel_foco: Optional[int] = Field(None, description="Nível de foco de 1 a 5")
  tempo_minutos: Optional[int] = Field(None, gt=0)
  comentario: Optional[str] = None
  titulo: Optional[str] = None

class FocoResponse(FocoBase):
  id: int
  data: datetime

  class Config:
    from_attributes = True
