from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


# ============================================================
# 📥 Schema de criação
# ============================================================

class DescarteCreate(BaseModel):
    """Schema de criação de registro de descarte"""
    usuario_id: int
    cooperativa_id: int
    tipo: str = Field(..., min_length=3, max_length=120, description="Tipo do descarte (plástico, eletrônico, vidro, etc.)")
    campo: Optional[str] = Field(None, max_length=255, description="Observação ou detalhe adicional do descarte")
    campo_tipo: Optional[str] = Field(None, max_length=120, description="Classificador adicional do tipo de descarte")

    class Config:
        from_attributes = True


# ============================================================
# ✏️ Schema de atualização (opcional)
# ============================================================

class DescarteUpdate(BaseModel):
    """Schema de atualização (opcional)"""
    tipo: Optional[str] = Field(None, min_length=3, max_length=120)
    campo: Optional[str] = Field(None, max_length=255)
    campo_tipo: Optional[str] = Field(None, max_length=120)

    class Config:
        from_attributes = True


# ============================================================
# 📤 Schema de saída
# ============================================================

class DescarteOut(BaseModel):
    """Schema completo de retorno do descarte"""
    id: int
    usuario_id: int
    cooperativa_id: int
    tipo: str
    campo: Optional[str] = None
    campo_tipo: Optional[str] = None
    data_descarte: datetime

    class Config:
        from_attributes = True
