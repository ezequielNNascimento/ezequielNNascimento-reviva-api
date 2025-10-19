from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field


# ============================================================
# 📥 Schemas de entrada (create / update / login)
# ============================================================

class UsuarioCreate(BaseModel):
    """Cadastro de novo usuário"""
    nome: str = Field(..., min_length=2, max_length=120)
    sobrenome: str = Field(..., min_length=2, max_length=120)
    email: EmailStr
    senha: str = Field(..., min_length=6)
    cpf: str = Field(..., min_length=11, max_length=11)


class UsuarioUpdate(BaseModel):
    """Atualização de dados do usuário"""
    nome: Optional[str] = Field(None, min_length=2, max_length=120)
    sobrenome: Optional[str] = Field(None, min_length=2, max_length=120)
    email: Optional[EmailStr] = None
    senha: Optional[str] = Field(None, min_length=6)
    ativo: Optional[bool] = None


class UsuarioLogin(BaseModel):
    """Credenciais de login"""
    email: EmailStr
    senha: str


# ============================================================
# 📤 Schemas de saída (response)
# ============================================================

class UsuarioOut(BaseModel):
    """Dados básicos do usuário (uso geral)"""
    id: int
    nome: str
    sobrenome: str
    email: str
    cpf: str
    pontos: int
    ativo: bool
    criado_em: datetime
    atualizado_em: datetime

    class Config:
        from_attributes = True


class UsuarioResponse(BaseModel):
    """Dados retornados em autenticação e perfis"""
    id: int
    nome: str
    sobrenome: str
    email: str
    cpf: str
    pontos: int
    ativo: bool

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    """Retorno de autenticação com token JWT"""
    access_token: str
    token_type: str = "bearer"
    expires_in: Optional[int] = None
    usuario: UsuarioResponse
