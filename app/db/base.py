"""
Arquivo base que centraliza a importação das models
para que o Alembic (ou scripts de migração) consiga detectá-las.
"""

from app.db.session import Base

# Importa todas as models para registro no metadata do SQLAlchemy
from app.models.usuario import Usuario
from app.models.categoria import Categoria
from app.models.denuncia import Denuncia
from app.models.denuncia_arquivo import DenunciaArquivo
from app.models.movimentacao import Movimentacao
from app.models.voluntariado import Voluntariado
from app.models.usuario_voluntario import UsuarioVoluntario
from app.models.historico_pontuacao import HistoricoPontuacao
from app.models.cooperativa import Cooperativa
from app.models.descarte import Descarte

__all__ = [
    "Base",
    "Usuario",
    "Categoria",
    "Denuncia",
    "DenunciaArquivo",
    "Movimentacao",
    "Voluntariado",
    "UsuarioVoluntario",
    "HistoricoPontuacao",
    "Cooperativa",
    "Descarte",
]
