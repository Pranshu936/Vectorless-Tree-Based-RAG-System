# app/schemas/document_schema.py

from pydantic import BaseModel, UUID4
from typing import Optional
from datetime import datetime


# =====================================
# Create Document Schema (Request)
# =====================================

class DocumentCreate(BaseModel):
    tenant_id: UUID4
    title: str
    description: Optional[str] = None
    content: str


# =====================================
# Update Document Schema (Optional)
# =====================================

class DocumentUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    content: Optional[str] = None
    is_active: Optional[bool] = None


# =====================================
# Document Response Schema
# =====================================

class DocumentResponse(BaseModel):
    id: UUID4
    tenant_id: UUID4
    title: str
    description: Optional[str]
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True  # Enables ORM -> Pydantic conversion