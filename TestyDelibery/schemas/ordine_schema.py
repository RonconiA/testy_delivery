from pydantic import BaseModel

class OrdineCreate(BaseModel):
    cliente_id: int
    ristorante_id: int

class OrdineResponse(OrdineCreate):
    id : int

    class Config:
        orm_mode = True



