from datetime import datetime
from sqlalchemy import String, Integer, DateTime, ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base

class Denuncia(Base):
    """Tabela de denúncias"""
    __tablename__ = "denuncias"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    titulo: Mapped[str] = mapped_column(String(255), nullable=False)
    descricao: Mapped[str] = mapped_column(Text, nullable=False)

    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    categoria_id: Mapped[int] = mapped_column(ForeignKey("categorias.id"), nullable=False)
    agregador_id: Mapped[int | None] = mapped_column(Integer, nullable=True)

    situacao: Mapped[str | None] = mapped_column(String(100), nullable=True)

    data_abertura: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    data_conclusao: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    latitude: Mapped[str] = mapped_column(String(100), nullable=True)
    longitude: Mapped[str] = mapped_column(String(100), nullable=True)

    # Relacionamentos
    categoria = relationship("Categoria", back_populates="denuncias")
    usuario = relationship("Usuario", back_populates="denuncias")
    arquivos = relationship("DenunciaArquivo", back_populates="denuncia", cascade="all, delete-orphan")
    movimentacoes = relationship("Movimentacao", back_populates="denuncia", cascade="all, delete-orphan")

