from pydantic import BaseModel

class PiattoBase(BaseModel):

    nome: str
    prezzo: float
    ristorante_id: int

class PiattoCreate(PiattoBase):
    pass

class PiattoResponse(PiattoBase):

    id: int

    class Config:

        orm_mode = True