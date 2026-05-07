from fastapi import APIRouter
from database import SessionLocal
from models.piatto import Piatto
from schemas.piatto_schema import PiattoCreate


router = APIRouter()

@router.post("/piatti")
def crea_piatto(piatto: PiattoCreate):
    db = SessionLocal()
    nuovo_piatto = Piatto(

        nome = piatto.nome,
        prezzo = piatto.prezzo,
        ristorante_id = piatto.ristorante_id
    )

    db.add(nuovo_piatto)
    db.commit()
    db.refresh(nuovo_piatto)
    db.close()

    return nuovo_piatto