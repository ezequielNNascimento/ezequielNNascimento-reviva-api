from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.schemas.usuario import UsuarioCreate, UsuarioLogin, UsuarioResponse, TokenResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix='/auth',tags=["Autenticação"])


@router.post("/register", response_model=UsuarioResponse, status_code=status.HTTP_201_CREATED)
def registrar_usuario(dados: UsuarioCreate, db: Session = Depends(get_db)):
    usuario = AuthService.registrar_usuario(db, dados)
    if not usuario:
        raise HTTPException(status_code=400, detail="E-mail já cadastrado.")
    return usuario


@router.post("/login", response_model=TokenResponse)
def login_usuario(dados: UsuarioLogin, db: Session = Depends(get_db)):
    token_response = AuthService.autenticar_usuario(db, dados.email, dados.senha)
    if not token_response:
        raise HTTPException(status_code=401, detail="Credenciais inválidas.")
    return token_response 
