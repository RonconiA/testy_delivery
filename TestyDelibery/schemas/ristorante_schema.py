from pydantic import BaseModel

class RistoranteBase(BaseModel):
    nome: str
    telefono: str
    tipologia_id: int

class RistoranteResponse(RistoranteBase):
    id: int
    class Config:
        orm_mode = True

