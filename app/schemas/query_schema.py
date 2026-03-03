# app/schemas/query_schema.py

from pydantic import BaseModel, UUID4, Field
from typing import Optional


# =====================================
# Optional Query Controls
# =====================================

class QueryOptions(BaseModel):
    top_k: Optional[int] = Field(
        default=None,
        description="Override default top_k retrieval value."
    )
    enable_fusion: Optional[bool] = Field(
        default=None,
        description="Enable or disable RAG-Fusion."
    )
    max_tree_depth: Optional[int] = Field(
        default=None,
        description="Override maximum tree navigation depth."
    )


# =====================================
# Main Query Request Schema
# =====================================

class QueryRequest(BaseModel):
    tenant_id: UUID4
    query: str = Field(..., min_length=1, max_length=500)
    options: Optional[QueryOptions] = None