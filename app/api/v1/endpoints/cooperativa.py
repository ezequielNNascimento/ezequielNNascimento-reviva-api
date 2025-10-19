from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.api.deps import get_db
from app.schemas.cooperativa import CooperativaOut
from app.services.cooperativa_service import CooperativaService

router = APIRouter(prefix="/cooperativas", tags=["Cooperativas"])

@router.get("/", response_model=List[CooperativaOut])
def listar_cooperativas(db: Session = Depends(get_db)):
    """Lista todas as cooperativas cadastradas."""
    return CooperativaService.listar_cooperativas(db)
