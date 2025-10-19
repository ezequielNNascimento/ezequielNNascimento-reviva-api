from datetime import datetime
from sqlalchemy import String, Integer, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class HistoricoPontuacao(Base):
    """Histórico de pontuações atribuídas aos usuários"""
    __tablename__ = "historico_pontuacoes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    pontuacao: Mapped[int] = mapped_column(Integer, nullable=False)
    data: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, nullable=False)
    acao: Mapped[str] = mapped_column(String(255), nullable=False)
    protocolo: Mapped[int] = mapped_column(Integer, nullable=True)

    # Relação com usuário
    usuario = relationship("Usuario", back_populates="historicos_pontuacao")
