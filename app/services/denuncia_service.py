from datetime import datetime
from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, UploadFile

from app.models.denuncia import Denuncia
from app.models.denuncia_arquivo import DenunciaArquivo
from app.models.movimentacao import Movimentacao
from app.schemas.denuncia import DenunciaOut, DenunciaCreate
from app.services.pontuacao_service import PontuacaoService
from app.services.arquivos_service import ArquivosService


class DenunciaService:
    @staticmethod
    def criar_denuncia(
        db: Session,
        dados: DenunciaCreate,
        usuario_id: int,
        arquivos: Optional[List[UploadFile]] = None
    
    ) -> DenunciaOut:
        """
        Cria uma nova denúncia com arquivos obrigatórios, movimentação inicial
        e pontuação para o usuário.
        """

        # 🔒 Garante pelo menos um arquivo
        if not arquivos or len(arquivos) == 0:
            raise HTTPException(
                status_code=400,
                detail="É necessário enviar pelo menos um arquivo."
            )

        # 🚀 Cria denúncia
        denuncia = Denuncia(
            titulo=dados.titulo,
            descricao=dados.descricao,
            usuario_id=usuario_id,
            categoria_id=dados.categoria_id,
            latitude=dados.latitude,
            longitude=dados.longitude,
            situacao="aberta",
            data_abertura=datetime.now(),
        )
        db.add(denuncia)
        db.commit()
        db.refresh(denuncia)

        # 📎 Salva arquivos (físico + registro)
        for arquivo in arquivos:
            caminho_salvo = ArquivosService.salvar_arquivo(arquivo, denuncia.id)
            denuncia_arquivo = DenunciaArquivo(
                denuncia_id=denuncia.id,
                real_name=arquivo.filename,
                caminho=caminho_salvo,
            )
            db.add(denuncia_arquivo)

        # 🧭 Movimentação inicial
        movimentacao = Movimentacao(
            denuncia_id=denuncia.id,
            situacao="aberta",
            data_mov=datetime.now(),
        )
        db.add(movimentacao)

        # 🏅 Pontuação (+5)
        PontuacaoService.registrar_pontuacao(
            db=db,
            usuario_id=usuario_id,
            pontos=5,
            acao="denuncia_registrada",
            protocolo=denuncia.id,
        )

        db.commit()
        db.refresh(denuncia)

        return DenunciaOut.model_validate(denuncia)

    # ------------------------------
    @staticmethod
    def listar_denuncias(db: Session) -> List[DenunciaOut]:
        """Lista todas as denúncias (admin ou público)"""
        denuncias = db.query(Denuncia).order_by(Denuncia.data_abertura.desc()).all()
        return [DenunciaOut.model_validate(d) for d in denuncias]

    # ------------------------------
    @staticmethod
    def listar_denuncias_usuario(db: Session, usuario_id: int) -> List[DenunciaOut]:
        """Lista todas as denúncias pertencentes a um usuário"""
        denuncias = (
            db.query(Denuncia)
            .filter(Denuncia.usuario_id == usuario_id)
            .order_by(Denuncia.data_abertura.desc())
            .all()
        )

        if not denuncias:
            return []

        return [DenunciaOut.model_validate(d) for d in denuncias]

    # ------------------------------
    @staticmethod
    def obter_denuncia(db: Session, denuncia_id: int, usuario_id: Optional[int] = None) -> DenunciaOut:
        """
        Obtém uma denúncia por ID.
        Se o usuário for informado, valida se ele é o dono.
        """
        denuncia = db.query(Denuncia).filter(Denuncia.id == denuncia_id).first()
        if not denuncia:
            raise HTTPException(status_code=404, detail="Denúncia não encontrada.")

        if usuario_id and denuncia.usuario_id != usuario_id:
            raise HTTPException(status_code=403, detail="Acesso negado a esta denúncia.")

        return DenunciaOut.model_validate(denuncia)
