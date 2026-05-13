from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

# DATABASE_URL ni config dan olganingiz ma'qul, hozircha namunaviy:
# DATABASE_URL = "postgresql+asyncpg://user:password@localhost/db_name"

async def get_session(engine) -> AsyncSession:
    async_session = sessionmaker(
        engine, class_=AsyncSession, expire_on_commit=False
    )
    async with async_session() as session:
        yield session