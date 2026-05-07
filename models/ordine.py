from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import ForeignKey

from database import Base

from models.cliente import Cliente
from models.ristorante import Ristorante


class Ordine(Base):

    __tablename__ = "ordini"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    cliente_id = Column(
        Integer,
        ForeignKey("clienti.id")
    )

    ristorante_id = Column(
        Integer,
        ForeignKey("ristoranti.id")
    )