# app/api/query_routes.py

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime

from app.core.database import get_db
from app.schemas.query_schema import QueryRequest
from app.schemas.response_schema import QueryResponse
from app.services.rag_service import RAGService
from app.security.input_validator import InputValidator
from app.security.prompt_guard import PromptGuard
from app.security.audit_logger import AuditLogger

router = APIRouter(prefix="/query", tags=["Query"])


@router.post("/", response_model=QueryResponse)
async def query_documents(
    payload: QueryRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    Main RAG query endpoint.
    """

    # Security layers
    validator = InputValidator()
    guard = PromptGuard()
    audit = AuditLogger()

    # Validate input
    validator.validate_query(payload.query)
    validator.validate_options(payload.options)

    # Prompt injection guard
    guard.validate(payload.query)

    # Run RAG pipeline
    rag_service = RAGService()

    start_time = datetime.utcnow()

    result = await rag_service.run(
        db=db,
        tenant_id=payload.tenant_id,
        query=payload.query,
        options=payload.options
    )

    end_time = datetime.utcnow()
    latency_ms = (end_time - start_time).total_seconds() * 1000

    # Audit successful query
    audit.log_query(
        tenant_id=payload.tenant_id,
        query=payload.query,
        latency_ms=latency_ms,
        confidence_score=result["confidence_score"]
    )

    return QueryResponse(
        query=payload.query,
        answer=result["answer"],
        confidence_score=result["confidence_score"],
        retrieved_nodes=result["retrieved_nodes"],
        latency_ms=latency_ms,
        timestamp=datetime.utcnow()
    )