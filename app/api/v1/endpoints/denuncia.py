from fastapi import APIRouter, Depends, UploadFile, File, Form
from typing import List
from sqlalchemy.orm import Session
from app.services.auth_service import AuthService
from app.models.usuario import Usuario
from app.api.deps import get_db
from app.schemas.denuncia import DenunciaCreate, DenunciaOut
from app.services.denuncia_service import DenunciaService

router = APIRouter(prefix='/denuncias',tags=["Denúncias"])


@router.post("/", response_model=DenunciaOut)
@router.post("/", response_model=DenunciaOut)
def criar_denuncia(
    titulo: str = Form(...),
    descricao: str = Form(...),
    categoria_id: int = Form(...),
    latitude: str | None = Form(None),
    longitude: str | None = Form(None),
    arquivos: List[UploadFile] = File(...),
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(AuthService.obter_usuario_logado)
):
    dados = DenunciaCreate(
        titulo=titulo,
        descricao=descricao,
        categoria_id=categoria_id,
        latitude=latitude,
        longitude=longitude,
    )
    return DenunciaService.criar_denuncia(db, dados, usuario.id, arquivos)


@router.get("/", response_model=List[DenunciaOut])
def listar_denuncias(db: Session = Depends(get_db),
    usuario: Usuario = Depends(AuthService.obter_usuario_logado)):
     return DenunciaService.listar_denuncias_usuario(db, usuario.id)


@router.get("/{denuncia_id}", response_model=DenunciaOut)
def obter_denuncia(denuncia_id: int, db: Session = Depends(get_db)):
    return DenunciaService.obter_denuncia(db, denuncia_id)
