from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


# ===============================================================
# 🎯 SCHEMA DE CRIAÇÃO (entrada)
# ===============================================================
class UsuarioVoluntarioCreate(BaseModel):
    """Usado para inscrever um usuário em um voluntariado"""
    voluntariado_id: int = Field(..., description="ID do voluntariado em que o usuário será inscrito")
    situacao: str = Field(default="pendente", description="Situação inicial da inscrição (ex: pendente, aprovado)")

    class Config:
        json_schema_extra = {
            "example": {
                "voluntariado_id": 1,
                "situacao": "pendente"
            }
        }


# ===============================================================
# 🎯 SCHEMA DE ATUALIZAÇÃO (opcional, caso precise editar)
# ===============================================================
class UsuarioVoluntarioUpdate(BaseModel):
    """Usado para atualizar a inscrição do voluntário"""
    situacao: Optional[str] = Field(None, description="Situação atual do voluntário")
    data_fim: Optional[datetime] = Field(None, description="Data de encerramento da participação")

    class Config:
        json_schema_extra = {
            "example": {
                "situacao": "concluído",
                "data_fim": "2025-12-10T17:30:00"
            }
        }


# ===============================================================
# 🎯 SCHEMA DE SAÍDA (retorno)
# ===============================================================
class UsuarioVoluntarioOut(BaseModel):
    """Retorno completo de uma inscrição de voluntário"""
    id: int
    usuario_id: int
    voluntariado_id: int
    situacao: str
    data_fim: Optional[datetime] = None

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 10,
                "usuario_id": 2,
                "voluntariado_id": 1,
                "situacao": "confirmado",
                "data_fim": None
            }
        }
