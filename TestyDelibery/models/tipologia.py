from sqlalchemy import String, Column, Integer
from database import Base

class Tipologia(Base):

    __tablename__ = "tipologie"

    id = Column(Integer, primary_key=True)
    nome = Column(String(100))



