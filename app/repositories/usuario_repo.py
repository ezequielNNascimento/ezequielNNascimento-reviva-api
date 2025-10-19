from app.models.usuario import Usuario
from app.repositories.base import BaseRepository


class UsuarioRepository(BaseRepository[Usuario]):
    """Repositório de Usuários."""

    def __init__(self):
        super().__init__(Usuario)

    def get_by_email(self, db, email: str):
        """Obtém usuário pelo e-mail."""
        return db.query(Usuario).filter(Usuario.email == email).first()
