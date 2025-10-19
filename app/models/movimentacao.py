from datetime import datetime
from sqlalchemy import String, Integer, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base
class Movimentacao(Base):
    """Histórico de movimentações das denúncias"""
    __tablename__ = "movimentacoes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    denuncia_id: Mapped[int] = mapped_column(ForeignKey("denuncias.id"), nullable=False)
    situacao: Mapped[str] = mapped_column(String(100), nullable=False)
    data_mov: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

    denuncia = relationship("Denuncia", back_populates="movimentacoes")