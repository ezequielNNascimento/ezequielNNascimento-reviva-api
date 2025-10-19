from datetime import datetime
from pydantic import BaseModel

class VoluntariadoOut(BaseModel):
    """Schema de saída (read-only) para oportunidades de voluntariado."""
    id: int
    titulo: str
    descricao: str
    data_inicio: datetime
    data_fim: datetime
    vagas: int

    class Config:
        from_attributes = True
