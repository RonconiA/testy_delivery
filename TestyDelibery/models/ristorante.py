from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

class Ristorante (Base):

    __tablename__ = "ristoranti"

    id = Column(Integer, primary_key=True)
    nome = Column(String(100))
    telefono = Column(String(20))

    tipologia_id = Column(Integer, ForeignKey("tipologie.id"))