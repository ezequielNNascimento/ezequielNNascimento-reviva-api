from typing import Generator
from app.db.session import SessionLocal


def get_db() -> Generator:
    """
    Retorna uma sessão de banco de dados por requisição.
    Fecha automaticamente ao final.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
