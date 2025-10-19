from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.core.config import settings


# Base declarativa para todas as models
class Base(DeclarativeBase):
    pass


# Engine SQLAlchemy (conexão com o banco)
engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,     # mostra SQL no terminal se DEBUG=True
    future=True,             # ativa novos recursos do SQLAlchemy 2.x
)


# SessionLocal: cada requisição FastAPI usa uma sessão independente
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


# Dependência padrão do FastAPI para injeção de sessão
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
