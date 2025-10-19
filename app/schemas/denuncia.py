from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field


# ------------------------------------------------------
# Saídas relacionadas
# ------------------------------------------------------
class DenunciaArquivoOut(BaseModel):
    id: int
    real_name: str
    caminho: str

    class Config:
        from_attributes = True


class MovimentacaoOut(BaseModel):
    id: int
    situacao: str
    data_mov: datetime

    class Config:
        from_attributes = True


# ------------------------------------------------------
# Entrada (CREATE / UPDATE)
# ------------------------------------------------------
class DenunciaCreate(BaseModel):
    titulo: str = Field(min_length=3)
    descricao: str
    categoria_id: int
    latitude: Optional[str] = None
    longitude: Optional[str] = None


class DenunciaUpdate(BaseModel):
    titulo: Optional[str] = None
    descricao: Optional[str] = None
    categoria_id: Optional[int] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None


# ------------------------------------------------------
# Saída completa
# ------------------------------------------------------
class DenunciaOut(BaseModel):
    id: int
    titulo: str
    descricao: str
    situacao: Optional[str]
    data_abertura: datetime
    data_conclusao: Optional[datetime]
    latitude: Optional[str]
    longitude: Optional[str]
    categoria_id: int
    usuario_id: int
    agregador_id: Optional[int] = None
    arquivos: List[DenunciaArquivoOut] = []
    movimentacoes: List[MovimentacaoOut] = []

    class Config:
        from_attributes = True
