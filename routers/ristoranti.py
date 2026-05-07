from fastapi import APIRouter
from database import SessionLocal
from models.ristorante import Ristorante
from models.piatto import Piatto

router = APIRouter()

@router.get("/ristoranti")
def get_ristoranti():

    db = SessionLocal()
    ristoranti = db.query(Ristorante).all()
    db.close()

    return ristoranti

@router.get("/ristoranti/{id}/menu")
def get_menu_ristorante(id: int):

    db = SessionLocal()
    piatti = db.query(Piatto).filter(
        Piatto.ristorante_id == id
    ).all()
    db.close()

    return piatti
