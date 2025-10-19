from sqlalchemy.orm import Session
from app.models.categoria import Categoria
from app.schemas.categoria import CategoriaOut
from typing import List


class CategoriaService:
    @staticmethod
    def listar_categorias(db: Session) -> List[CategoriaOut]:
        """Lista todas as categorias cadastradas"""
        categorias = db.query(Categoria).order_by(Categoria.nome.asc()).all()
        return [CategoriaOut.model_validate(cat) for cat in categorias]
