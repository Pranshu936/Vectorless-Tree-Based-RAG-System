# app/schemas/response_schema.py

from pydantic import BaseModel, UUID4
from typing import List, Optional
from datetime import datetime


# =====================================
# Retrieved Node Metadata
# =====================================

class RetrievedNodeInfo(BaseModel):
    node_id: UUID4
    title: str
    level: int
    relevance_score: Optional[float] = None


# =====================================
# Main Query Response
# =====================================

class QueryResponse(BaseModel):
    query: str
    answer: str
    confidence_score: Optional[float]
    retrieved_nodes: List[RetrievedNodeInfo]
    latency_ms: Optional[float]
    timestamp: datetime


# =====================================
# Standard Error Response
# =====================================

class ErrorResponse(BaseModel):
    error: str
    details: Optional[str] = None