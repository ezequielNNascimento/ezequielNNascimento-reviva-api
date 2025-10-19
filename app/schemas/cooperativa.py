from pydantic import BaseModel
from typing import Optional

class CooperativaOut(BaseModel):
    """Schema de saída de cooperativas."""
    id: int
    nome: str
    tipo: str
    endereco: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None

    class Config:
        from_attributes = True
