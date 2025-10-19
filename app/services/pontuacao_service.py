from datetime import datetime
from sqlalchemy.orm import Session
from app.models.usuario import Usuario
from app.models.historico_pontuacao import HistoricoPontuacao


class PontuacaoService:
    @staticmethod
    def registrar_pontuacao(
        db: Session,
        usuario_id: int,
        pontos: int,
        acao: str,
        protocolo: int | None = None
    ) -> None:
        """
        Registra pontuação no histórico e atualiza o total do usuário.

        Args:
            db: Sessão ativa do banco de dados.
            usuario_id: ID do usuário que receberá os pontos.
            pontos: Quantidade de pontos a adicionar (ou subtrair, se negativo).
            acao: Descrição da ação (ex: 'denuncia_registrada', 'voluntariado_concluido').
            protocolo: Opcional — id de referência (denúncia, voluntariado etc.).
        """

        # Busca usuário
        usuario = db.query(Usuario).filter(Usuario.id == usuario_id).first()
        if not usuario:
            raise ValueError("Usuário não encontrado para registrar pontuação.")

        # Atualiza saldo total de pontos
        usuario.pontos += pontos
        db.add(usuario)

        # Cria registro no histórico
        historico = HistoricoPontuacao(
            usuario_id=usuario_id,
            pontuacao=pontos,
            data=datetime.now(),
            acao=acao,
            protocolo=protocolo
        )
        db.add(historico)

        db.commit()
