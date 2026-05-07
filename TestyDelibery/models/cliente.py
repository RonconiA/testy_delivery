from sqlalchemy import Column, Integer, String
from database import Base

class Cliente(Base):
    __tablename__ = "clienti"
    id = Column(Integer, primary_key=True)
    nome = Column(String(100))
    email = Column(String(100))
    indirizzo = Column(String(200))
