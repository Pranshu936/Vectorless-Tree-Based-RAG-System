# app/api/health.py

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text

from app.core.database import get_db

router = APIRouter(tags=["Health"])


# =====================================
# Basic Health Check
# =====================================

@router.get("/health")
async def health_check():
    return {
        "status": "ok",
        "service": "TreeRAG Pro"
    }


# =====================================
# Readiness Check (DB Connection)
# =====================================

@router.get("/ready")
async def readiness_check(
    db: AsyncSession = Depends(get_db)
):
    try:
        await db.execute(text("SELECT 1"))
        return {
            "status": "ready",
            "database": "connected"
        }
    except Exception:
        return {
            "status": "not_ready",
            "database": "disconnected"
        }