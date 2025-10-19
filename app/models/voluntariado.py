from datetime import datetime
from sqlalchemy import String, Integer, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class Voluntariado(Base):
    """Tabela de oportunidades de voluntariado"""
    __tablename__ = "voluntariados"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    titulo: Mapped[str] = mapped_column(String(255), nullable=False)
    descricao: Mapped[str] = mapped_column(Text, nullable=False)
    data_inicio: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    data_fim: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    vagas: Mapped[int] = mapped_column(Integer, nullable=False)

    # Relacionamento com usuários voluntários
    usuarios_voluntarios = relationship(
        "UsuarioVoluntario",
        back_populates="voluntariado",
        cascade="all, delete-orphan"
    )
