# app/core/database.py

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    create_async_engine,
    async_sessionmaker,
)
from sqlalchemy.orm import declarative_base
from sqlalchemy import text
from app.config import settings


# ==========================================
# Async Engine (Neon-compatible)
# ==========================================

engine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    pool_pre_ping=True,
)


# ==========================================
# Session Factory
# ==========================================

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


# ==========================================
# Base Model
# ==========================================

Base = declarative_base()


# ==========================================
# Dependency (FastAPI)
# ==========================================

async def get_db() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        yield session


# ==========================================
# Initialize DB (Startup Check)
# ==========================================

async def init_db():
    """
    Verifies database connection on startup.
    """
    try:
        async with engine.begin() as conn:
            await conn.execute(text("SELECT 1"))
        print("✅ Database connection successful.")
    except Exception as e:
        print("❌ Database connection failed.")
        raise e