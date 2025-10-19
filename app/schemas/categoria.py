from typing import Optional
from pydantic import BaseModel


class CategoriaOut(BaseModel):
    """Schema de saída para categorias de denúncias"""
    id: int
    nome: str
    descricao: Optional[str] = None

    class Config:
        from_attributes = True
