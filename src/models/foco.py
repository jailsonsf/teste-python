from sqlalchemy import Column, Integer, String, DateTime, func

from src.database.db import Base

class Foco(Base):
  __tablename__ = 'focos'
  
  id = Column(Integer, primary_key=True)
  nivel_foco = Column(Integer)
  tempo_minutos = Column(Integer)
  comentario = Column(String)
  titulo = Column(String)
  data = Column(DateTime, server_default=func.now())
