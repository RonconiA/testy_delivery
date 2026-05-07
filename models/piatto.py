from sqlalchemy import Column, Integer, String, Float, ForeignKey
from database import Base

class Piatto(Base):
    __tablename__ = "piatti"

    id = Column(Integer, primary_key=True)
    nome = Column(String(100))
    prezzo = Column(Float)
    ristorante_id = Column(Integer, ForeignKey("ristoranti.id"))