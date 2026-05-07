from pydantic import BaseModel

class ClienteBase(BaseModel):
    nome: str
    email: str
    indirizzo: str

class ClienteResponse(ClienteBase):
    id: int
    class Config:

        orm_mode = True