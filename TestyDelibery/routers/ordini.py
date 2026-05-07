from fastapi import APIRouter

router = APIRouter()

@router.post("/ordine")
def crea_ordine():
    return {"Messagio": "Ordine creata"}

@router.get("/ordine")
def get_ordini():
    return {"messagio": "Lista ordini"}