from sqlalchemy import Column, Integer, ForeignKey, String
from database import Base

class Ordine(Base):
    id = Column(Integer, primary_key=True )
    cliente_id = Column(Integer,ForeignKey("clienti.id"))
    ristorante_id = Column(Integer, ForeignKey("ristorante.id"))

