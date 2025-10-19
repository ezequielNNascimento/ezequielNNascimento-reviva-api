from sqlalchemy.orm import Session
from typing import List
from app.models.cooperativa import Cooperativa
from app.schemas.cooperativa import CooperativaOut

class CooperativaService:
    """Regras de listagem e manipulação de cooperativas."""

    @staticmethod
    def listar_cooperativas(db: Session) -> List[CooperativaOut]:
        """Retorna todas as cooperativas cadastradas."""
        cooperativas = db.query(Cooperativa).order_by(Cooperativa.nome.asc()).all()
        return [CooperativaOut.model_validate(c) for c in cooperativas]
