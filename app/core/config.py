from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
import os

class Settings(BaseSettings):
    """Configurações globais da aplicação"""

    # Gerais
    APP_NAME: str = Field(default="Wise Finance")
    DEBUG: bool = Field(default=True)

    # Banco de dados
    DATABASE_URL: str

    # Segurança
    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=60)
    ALGORITHM: str = Field(default="HS256")

    # Metadata
    VERSION: str = Field(default="1.0.0")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )
    MEDIA_DIR: str = os.path.join(os.getcwd(), "uploads")
# Instância global de configurações
settings = Settings()
