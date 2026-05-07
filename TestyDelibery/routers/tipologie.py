from fastapi import APIRouter

from database import SessionLocal

from models.tipologia import Tipologia
from models.ristorante import Ristorante

from schemas.tipologia_schema import TipologiaResponse
router = APIRouter()

@router.get(
    "/tipologie",
    response_model=list[TipologiaResponse]
)
def get_tipologie():

    db = SessionLocal()
    tipologie = db.query(Tipologia).all()
    db.close()

    return tipologie


@router.get("/tipologie/{id}/ristoranti")
def get_ristoranti_tipologia(id: int):

    db = SessionLocal()
    ristoranti = db.query(Ristorante).filter(
        Ristorante.tipologia_id == id
    ).all()
    db.close()

    return ristoranti