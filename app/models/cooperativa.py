from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base


class Cooperativa(Base):
    """Tabela de cooperativas de reciclagem e descarte"""
    __tablename__ = "cooperativas"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nome: Mapped[str] = mapped_column(String(255), nullable=False)
    longitude: Mapped[str] = mapped_column(String(100), nullable=True)
    latitude: Mapped[str] = mapped_column(String(100), nullable=True)
    endereco: Mapped[str] = mapped_column(String(255), nullable=True)
    tipo: Mapped[str] = mapped_column(String(120), nullable=False)

    # Relacionamento com descartes
    descartes = relationship(
        "Descarte",
        back_populates="cooperativa",
        cascade="all, delete-orphan"
    )
