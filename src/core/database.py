from sqlalchemy.ext.asyncio import (
    create_async_engine, AsyncSession, async_sessionmaker
)
from src.core.settings import get_settings
from sqlalchemy.orm import declarative_base

Base = declarative_base()

config = get_settings()

engine = create_async_engine(
    url=config.DATABASE_URL,
    echo=config.DATABASE_ECHO,
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False,
)

async def get_session():
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception as e:
            print(e)
            await session.rollback()
            raise
        finally:
            await session.close()