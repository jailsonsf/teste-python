from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class DiagnosticoBase(BaseModel):
  media_nivel_foco: float
  total_tempo_minutos: int
  feedback: Optional[str] = None
  data: datetime

class DiagnosticoResponse(DiagnosticoBase):
  class Config:
    from_attributes = True
