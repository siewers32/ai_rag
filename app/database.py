from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlmodel import SQLModel, text
import tomllib  # Gebruik 'import toml' als je Python < 3.11 draait

with open("config.toml", "rb") as f:
    config = tomllib.load(f)

engine = create_async_engine(config["database"]["url"])
# engine = create_async_engine("postgresql+asyncpg://rag:rag@db/rag")

# De sessie-maker configuratie
async_session_maker = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)

async def init_db():
    async with engine.begin() as conn:
        # Extensie installeren
        await conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
        # Tabellen aanmaken (dit moet in een asynchrone context)
        await conn.run_sync(SQLModel.metadata.create_all)

# Helper om een sessie te krijgen
async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session