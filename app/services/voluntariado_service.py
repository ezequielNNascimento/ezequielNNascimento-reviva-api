from sqlalchemy.orm import Session
from sqlalchemy import and_
from fastapi import HTTPException, status

from app.models.voluntariado import Voluntariado
from app.models.usuario_voluntario import UsuarioVoluntario
from app.schemas.usuario_voluntario import UsuarioVoluntarioOut
from app.schemas.voluntariado import VoluntariadoOut


class VoluntariadoService:
    """Regras de negócio relacionadas aos voluntariados e inscrições."""

    @staticmethod
    def listar_disponiveis(db: Session, usuario_id: int):
        """Lista voluntariados em que o usuário AINDA NÃO está inscrito."""
        subquery = (
            db.query(UsuarioVoluntario.voluntariado_id)
            .filter(UsuarioVoluntario.usuario_id == usuario_id)
            .subquery()
        )

        voluntariados = db.query(Voluntariado).filter(~Voluntariado.id.in_(subquery)).all()
        return [VoluntariadoOut.model_validate(v) for v in voluntariados]

    @staticmethod
    def listar_meus(db: Session, usuario_id: int):
        """Lista os voluntariados em que o usuário já está inscrito."""
        inscricoes = (
            db.query(UsuarioVoluntario)
            .filter(UsuarioVoluntario.usuario_id == usuario_id)
            .all()
        )

        return [UsuarioVoluntarioOut.model_validate(i) for i in inscricoes]

    @staticmethod
    def inscrever_usuario(db: Session, usuario_id: int, voluntariado_id: int):
        """Inscreve o usuário logado em um voluntariado."""

        # Verifica duplicidade
        existente = (
            db.query(UsuarioVoluntario)
            .filter(
                and_(
                    UsuarioVoluntario.usuario_id == usuario_id,
                    UsuarioVoluntario.voluntariado_id == voluntariado_id,
                )
            )
            .first()
        )

        if existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Você já está inscrito neste voluntariado."
            )

        inscricao = UsuarioVoluntario(
            usuario_id=usuario_id,
            voluntariado_id=voluntariado_id,
            situacao="pendente"
        )

        db.add(inscricao)
        db.commit()
        db.refresh(inscricao)

        return UsuarioVoluntarioOut.model_validate(inscricao)
    @staticmethod
    def obter_detalhes_meu(db: Session, usuario_id: int, voluntariado_id: int):
        """Obtém os detalhes de um voluntariado em que o usuário está inscrito."""

        inscricao = (
            db.query(UsuarioVoluntario)
            .filter_by(usuario_id=usuario_id, voluntariado_id=voluntariado_id)
            .first()
        )

        if not inscricao:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Você não está inscrito neste voluntariado."
            )

        voluntariado = db.query(Voluntariado).filter_by(id=voluntariado_id).first()
        if not voluntariado:
            raise HTTPException(status_code=404, detail="Voluntariado não encontrado.")

        voluntariado_out = VoluntariadoOut.model_validate(voluntariado)
        return {
            "voluntariado": voluntariado_out,
            "inscricao": UsuarioVoluntarioOut.model_validate(inscricao)
        }