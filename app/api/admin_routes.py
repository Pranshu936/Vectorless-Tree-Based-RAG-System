# app/api/admin_routes.py

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.core.database import get_db
from app.models.query_log import QueryLog
from app.models.document import Document
from app.tree_index.tree_builder import TreeBuilder
from app.ingestion.parser import DocumentParser
from app.ingestion.cleaner import DocumentCleaner
from app.security.access_control import AccessControl

router = APIRouter(prefix="/admin", tags=["Admin"])


# =====================================
# Get Recent Query Logs
# =====================================

@router.get("/query-logs")
async def list_query_logs(
    limit: int = 20,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(QueryLog)
        .order_by(QueryLog.created_at.desc())
        .limit(limit)
    )

    logs = result.scalars().all()

    return logs


# =====================================
# System Stats
# =====================================

@router.get("/stats")
async def system_stats(
    db: AsyncSession = Depends(get_db)
):
    total_documents = await db.scalar(
        select(func.count()).select_from(Document)
    )

    total_queries = await db.scalar(
        select(func.count()).select_from(QueryLog)
    )

    return {
        "total_documents": total_documents,
        "total_queries": total_queries
    }


# =====================================
# Reindex Document
# =====================================

@router.post("/reindex/{document_id}")
async def reindex_document(
    document_id: str,
    tenant_id: str,
    db: AsyncSession = Depends(get_db)
):
    access_control = AccessControl()

    # Validate access
    document = await access_control.validate_document_access(
        db,
        tenant_id,
        document_id
    )

    # Clean and parse again
    cleaner = DocumentCleaner()
    cleaned_content = cleaner.clean(document.content)

    parser = DocumentParser()
    sections = parser.parse(cleaned_content)

    # Delete old tree nodes
    from app.models.tree_node import TreeNode
    await db.execute(
        TreeNode.__table__.delete().where(
            TreeNode.document_id == document.id
        )
    )
    await db.commit()

    # Rebuild tree
    tree_builder = TreeBuilder()
    await tree_builder.build_and_store(
        db=db,
        document_id=document.id,
        sections=sections
    )

    return {"message": "Document reindexed successfully."}