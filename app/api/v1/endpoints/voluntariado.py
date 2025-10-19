from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.api.deps import get_db
from app.services.auth_service import AuthService
from app.services.voluntariado_service import VoluntariadoService
from app.models.usuario import Usuario
from app.schemas.voluntariado import VoluntariadoOut
from app.schemas.usuario_voluntario import UsuarioVoluntarioOut

router = APIRouter(prefix="/voluntariados", tags=["Voluntariado"])


@router.get("/disponiveis", response_model=List[VoluntariadoOut])
def listar_disponiveis(
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(AuthService.obter_usuario_logado)
):
    """Lista os voluntariados disponíveis (onde o usuário ainda não está inscrito)."""
    return VoluntariadoService.listar_disponiveis(db, usuario.id)


@router.get("/meus", response_model=List[UsuarioVoluntarioOut])
def listar_meus_voluntariados(
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(AuthService.obter_usuario_logado)
):
    """Lista os voluntariados nos quais o usuário está inscrito."""
    return VoluntariadoService.listar_meus(db, usuario.id)


@router.post("/inscrever/{voluntariado_id}", response_model=UsuarioVoluntarioOut)
def inscrever_em_voluntariado(
    voluntariado_id: int,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(AuthService.obter_usuario_logado)
):
    """Inscreve o usuário logado em um voluntariado."""
    return VoluntariadoService.inscrever_usuario(db, usuario.id, voluntariado_id)
@router.get("/meus/{voluntariado_id}")
def obter_detalhes_meu_voluntariado(
    voluntariado_id: int,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(AuthService.obter_usuario_logado)
):
    """Obtém os detalhes de um voluntariado em que o usuário está inscrito."""
    return VoluntariadoService.obter_detalhes_meu(db, usuario.id, voluntariado_id)
