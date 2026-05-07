from pydantic import BaseModel


from pydantic import BaseModel
from pydantic import ConfigDict

class TipologiaBase(BaseModel):
        nome: str

class TipologiaResponse(TipologiaBase):
        id: int

        model_config = ConfigDict(
            from_attributes=True
        )