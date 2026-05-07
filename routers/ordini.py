from fastapi import APIRouter

from database import SessionLocal

from models.ordine import Ordine

from schemas.ordine_schema import OrdineCreate


router = APIRouter()


@router.post("/ordine")
def crea_ordine(ordine: OrdineCreate):

    db = SessionLocal()

    nuovo_ordine = Ordine(

        cliente_id = ordine.cliente_id,

        ristorante_id = ordine.ristorante_id
    )

    db.add(nuovo_ordine)

    db.commit()

    db.refresh(nuovo_ordine)

    db.close()

    return nuovo_ordine


@router.get("/ordine")
def get_ordini():

    db = SessionLocal()

    ordini = db.query(Ordine).all()

    db.close()

    return ordini

