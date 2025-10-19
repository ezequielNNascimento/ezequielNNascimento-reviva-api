from datetime import datetime
from sqlalchemy import String, Integer, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class Descarte(Base):
    """Tabela de registros de descartes realizados pelos usuários"""
    __tablename__ = "descartes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    cooperativa_id: Mapped[int] = mapped_column(ForeignKey("cooperativas.id"), nullable=False)

    data_descarte: Mapped[datetime] = mapped_column(DateTime, default=datetime.now, nullable=False)
    tipo: Mapped[str] = mapped_column(String(120), nullable=False)

    # Campos genéricos "Campo" e "Tipo" do diagrama foram interpretados como observações opcionais
    campo: Mapped[str | None] = mapped_column(String(255), nullable=True)
    campo_tipo: Mapped[str | None] = mapped_column(String(120), nullable=True)

    # Relacionamentos
    usuario = relationship("Usuario", back_populates="descartes")
    cooperativa = relationship("Cooperativa", back_populates="descartes")