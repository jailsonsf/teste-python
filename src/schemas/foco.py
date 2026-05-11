from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class FocoBase(BaseModel):
  nivel_foco: int = Field(..., gt=1, le=5, description="Nível de foco de 1 a 5")
  tempo_minutos: int = Field(..., gt=0)
  comentario: str = Field(..., min_length=25, max_length=200, description="Comentário sobre a sessão de foco")
  titulo: Optional[str] = None

class FocoCreate(FocoBase):
  pass

class FocoUpdate(BaseModel):
  id: int
  nivel_foco: Optional[int] = Field(None, gt=1, le=5, description="Nível de foco de 1 a 5")
  tempo_minutos: Optional[int] = Field(None, gt=0)
  comentario: Optional[str] = Field(None, min_length=25, max_length=200, description="Comentário sobre a sessão de foco")
  titulo: Optional[str] = None

class FocoResponse(FocoBase):
  id: int
  data: datetime

  class Config:
    from_attributes = True
