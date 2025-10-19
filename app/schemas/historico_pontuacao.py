from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class HistoricoPontuacaoOut(BaseModel):
    """Schema de saída do histórico de pontuação"""
    id: int
    usuario_id: int
    pontuacao: int
    data: datetime
    acao: str
    protocolo: Optional[int] = None

    class Config:
        from_attributes = True
