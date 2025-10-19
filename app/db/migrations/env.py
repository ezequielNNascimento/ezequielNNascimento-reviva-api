from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context

# Importa o Base e as configs do projeto
from app.db.base import Base
from app.core.config import settings

# --- Configurações do Alembic ---
config = context.config

# Lê o arquivo de configuração do Alembic (para logs)
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Define a URL do banco via settings
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

# Informa ao Alembic onde estão as models
target_metadata = Base.metadata


# --- Funções padrão do Alembic ---

def run_migrations_offline():
    """Executa migrations em modo offline (sem conexão direta)."""
    url = settings.DATABASE_URL
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Executa migrations conectando-se ao banco."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)

        with context.begin_transaction():
            context.run_migrations()


# --- Execução principal ---
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
