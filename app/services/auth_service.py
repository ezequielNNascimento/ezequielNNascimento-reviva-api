from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from typing import Optional

from app.core.config import settings
from app.repositories.usuario_repo import UsuarioRepository
from app.schemas.usuario import UsuarioCreate, UsuarioResponse, TokenResponse
from app.core.security import gerar_hash_senha, verificar_senha, criar_token_jwt
from app.db.session import SessionLocal
from app.models.usuario import Usuario

repo = UsuarioRepository()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


class AuthService:
    """Regras de autenticação e registro de usuários."""

    @staticmethod
    def registrar_usuario(db: Session, dados: UsuarioCreate) -> Optional[UsuarioResponse]:
        """Cria novo usuário se o e-mail ainda não existir."""
        existente = repo.get_by_email(db, dados.email)
        if existente:
            return None

        senha_hash = gerar_hash_senha(dados.senha)

        novo_usuario = repo.create(db, {
            "nome": dados.nome,
            "sobrenome": dados.sobrenome,
            "email": dados.email,
            "senha_hash": senha_hash,
            "cpf": dados.cpf,
        })

        return UsuarioResponse.model_validate(novo_usuario)

    @staticmethod
    def autenticar_usuario(db: Session, email: str, senha: str) -> Optional[TokenResponse]:
        """Autentica e retorna token + dados do usuário."""
        usuario = repo.get_by_email(db, email)
        if not usuario:
            return None

        if not verificar_senha(senha, usuario.senha_hash):
            return None

        token = criar_token_jwt({
            "sub": str(usuario.id),
            "email": usuario.email,
        })

        return TokenResponse(
            access_token=token,
            token_type="bearer",
            usuario=UsuarioResponse.model_validate(usuario)
        )

    @staticmethod
    def obter_usuario_logado(token: str = Depends(oauth2_scheme)):
        """Decodifica o JWT e retorna o usuário autenticado"""
        credenciais_excecao = HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido ou expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )

        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
            usuario_id: int = payload.get("sub")
            if usuario_id is None:
                raise credenciais_excecao
        except JWTError:
            raise credenciais_excecao

        db = SessionLocal()
        try:
            usuario = db.query(Usuario).filter(Usuario.id == usuario_id).first()
            if usuario is None:
                raise credenciais_excecao
            return usuario
        finally:
            db.close()
