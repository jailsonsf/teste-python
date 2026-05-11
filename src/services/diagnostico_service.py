from datetime import datetime
from sqlalchemy.orm import Session

from src.schemas.diagnostico import DiagnosticoResponse

from src.repositories.foco_repository import FocoRepository

class DiagnosticoService:
  @staticmethod
  def diagnostico(db: Session) -> DiagnosticoResponse:
    focos = FocoRepository.get_all(db=db)
    quantidade_focos = len(focos)
    media_nivel_foco = sum(foco.nivel_foco for foco in focos) / len(focos) if focos else 0
    total_tempo_minutos = sum(foco.tempo_minutos for foco in focos)
    feedback = ""

    if media_nivel_foco <= 3.0:
      feedback = "Seu nível de foco está baixo. Tente eliminar distrações e criar um ambiente mais propício para a concentração."
    elif media_nivel_foco > 3.0:
      feedback = "Excelente trabalho! Seu nível de foco está alto. Continue assim!."

    diagnostico = { 
      "media_nivel_foco": media_nivel_foco,
      "total_tempo_minutos": total_tempo_minutos,
      "feedback": feedback,
      "quantidade_focos": quantidade_focos,
      "data": datetime.now()
    }

    return DiagnosticoResponse(**diagnostico)
