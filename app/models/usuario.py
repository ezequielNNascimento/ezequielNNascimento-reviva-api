from datetime import datetime
from sqlalchemy import String, Boolean, DateTime, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class Usuario(Base):
    """Tabela de usuários do sistema"""
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nome: Mapped[str] = mapped_column(String(120), nullable=False)
    sobrenome: Mapped[str] = mapped_column(String(120), nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False, index=True)
    senha_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    cpf: Mapped[str] = mapped_column(String(11), unique=True, nullable=False)
    pontos: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    ativo: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    criado_em: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    atualizado_em: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.now, onupdate=datetime.now
    )

    # ----------------------------
    # 🔗 RELACIONAMENTOS
    # ----------------------------

    # Denúncias feitas pelo usuário
    denuncias = relationship(
        "Denuncia",
        back_populates="usuario",
        cascade="all, delete-orphan"
    )

    # Histórico de pontuações
    historicos_pontuacao = relationship(
        "HistoricoPontuacao",
        back_populates="usuario",
        cascade="all, delete-orphan"
    )

    # Participações em voluntariados
    usuarios_voluntarios = relationship(
        "UsuarioVoluntario",
        back_populates="usuario",
        cascade="all, delete-orphan"
    )

    # Registros de descartes
    descartes = relationship(
        "Descarte",
        back_populates="usuario",
        cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Usuario id={self.id} nome='{self.nome} {self.sobrenome}' ativo={self.ativo}>"
