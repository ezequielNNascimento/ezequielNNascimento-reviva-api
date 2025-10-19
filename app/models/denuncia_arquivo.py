from sqlalchemy import String, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.session import Base
class DenunciaArquivo(Base):
    """Arquivos vinculados a denúncias"""
    __tablename__ = "denuncias_arquivos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    caminho: Mapped[str] = mapped_column(String(255), nullable=False)
    real_name: Mapped[str] = mapped_column(String(255), nullable=False)
    denuncia_id: Mapped[int] = mapped_column(ForeignKey("denuncias.id"), nullable=False)

    denuncia = relationship("Denuncia", back_populates="arquivos")
