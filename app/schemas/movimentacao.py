from datetime import datetime
from pydantic import BaseModel


class MovimentacaoOut(BaseModel):
    """Schema de saída para histórico de movimentações da denúncia"""
    id: int
    denuncia_id: int
    situacao: str
    data_mov: datetime

    class Config:
        from_attributes = True
