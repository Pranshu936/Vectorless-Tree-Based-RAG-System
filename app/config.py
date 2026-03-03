# app/config.py

from pydantic import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # =====================================
    # App Settings
    # =====================================
    APP_NAME: str = "TreeRAG Pro"
    DEBUG: bool = True

    # =====================================
    # Database (Neon PostgreSQL)
    # Example:
    # postgresql+asyncpg://user:password@ep-xyz.neon.tech/dbname?sslmode=require
    # =====================================
    DATABASE_URL: str

    # =====================================
    # Retrieval Settings
    # =====================================
    TOP_K: int = 5
    MAX_TREE_DEPTH: int = 3
    ENABLE_RAG_FUSION: bool = True
    NUM_QUERY_REFORMS: int = 3

    # =====================================
    # LLM Settings
    # =====================================
    LLM_PROVIDER: str = "openai"  # or "local"
    OPENAI_API_KEY: Optional[str] = None
    OPENAI_MODEL: str = "gpt-4o-mini"

    # =====================================
    # Security
    # =====================================
    ENABLE_PROMPT_GUARD: bool = True
    ENABLE_TENANT_FILTER: bool = True
    MAX_QUERY_LENGTH: int = 500

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()