from pydantic import BaseModel


class OrdineBase(BaseModel):

    cliente_id: int

    ristorante_id: int


class OrdineCreate(OrdineBase):
    pass


class OrdineResponse(OrdineBase):

    id: int

    class Config:

        orm_mode = True


