import asyncio
import tomllib
from logging.config import fileConfig
from sqlalchemy import pool
from sqlalchemy import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config
from alembic import context
import sys
from pathlib import Path

# Voeg de project root toe aan sys.path
sys.path.append(str(Path(__file__).parent.parent))

from sqlmodel import SQLModel
# CRUCIAAL: Importeer je model zodat deze zich registreert in SQLModel.metadata
from database.models import DocumentChunk 

# Nu bevat SQLModel.metadata de tabel-informatie van DocumentChunk
target_metadata = SQLModel.metadata
# Koppel SQLModel metadata
print(f"Geregistreerde tabellen: {list(SQLModel.metadata.tables.keys())}")


# sys.path.append(str(Path(__file__).parent.parent))

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)


def render_item(type_, obj, autogen_context):
    """Zorgt dat pgvector.sqlalchemy.Vector correct wordt gerenderd."""
    # print(f"Render item: {type_}, {obj}")
    if str(type_).find("VECTOR") != -1:
        return "pgvector.sqlalchemy.Vector(dim=%d)" % type_.dim
    else :
        return f"sqlmodel.sql.sqltypes.{type_}"   

def get_db_url():
    with open("config.toml", "rb") as f:
        config_dict = tomllib.load(f)
        print(config_dict["database"]["url"])
        return config_dict["database"]["url"]

def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = get_db_url()
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        user_module_prefix=None,
        include_object=None,
        dialect_opts={"paramstyle": "pyformat"},
    )

    with context.begin_transaction():
        context.run_migrations()    
        

def do_run_migrations(connection: Connection) -> None:
    """Deze functie draait binnen de asynchrone loop."""
    context.configure(
        connection=connection, 
        target_metadata=target_metadata,
        user_module_prefix=None,
        include_object=None
    )

    with context.begin_transaction():
        context.run_migrations()

async def run_async_migrations() -> None:
    """Maakt een async engine en draait de migraties."""
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
        url=get_db_url()
    )
    async with connectable.connect() as connection:
            # Cruciaal: Gebruik run_sync om de brug te slaan
            await connection.run_sync(do_run_migrations)

    await connectable.dispose()


def run_migrations_online() -> None:
    """De entrypoint voor online migraties."""
    try:
        asyncio.run(run_async_migrations())
    except Exception as e:
        print(f"Fout tijdens migratie: {e}")

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()