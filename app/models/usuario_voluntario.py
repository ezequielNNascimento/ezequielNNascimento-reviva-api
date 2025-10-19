from datetime import datetime
from sqlalchemy import String, Integer, DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base

class UsuarioVoluntario(Base):
    """Tabela de inscrições de usuários em voluntariados"""
    __tablename__ = "usuarios_voluntarios"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    voluntariado_id: Mapped[int] = mapped_column(ForeignKey("voluntariados.id"), nullable=False)

    situacao: Mapped[str] = mapped_column(String(100), nullable=False)
    data_fim: Mapped[datetime] = mapped_column(DateTime, nullable=True)

    # Relacionamentos
    voluntariado = relationship("Voluntariado", back_populates="usuarios_voluntarios")
    usuario = relationship("Usuario", back_populates="usuarios_voluntarios")