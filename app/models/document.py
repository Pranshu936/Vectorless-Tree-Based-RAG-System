# app/models/document.py

from sqlalchemy import (
    Column,
    String,
    Text,
    DateTime,
    ForeignKey,
    Boolean,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid

from app.core.database import Base


class Document(Base):
    __tablename__ = "documents"

    # =====================================
    # Primary Key
    # =====================================
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    # =====================================
    # Multi-Tenant Support
    # =====================================
    tenant_id = Column(UUID(as_uuid=True), nullable=False)

    # =====================================
    # Basic Metadata
    # =====================================
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)

    # =====================================
    # Raw Document Content
    # =====================================
    content = Column(Text, nullable=False)

    # =====================================
    # Optional: Tree JSON (Hierarchical Index)
    # Stored as serialized JSON string
    # =====================================
    tree_structure = Column(Text, nullable=True)

    # =====================================
    # Soft Delete
    # =====================================
    is_active = Column(Boolean, default=True)

    # =====================================
    # Timestamps
    # =====================================
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    def __repr__(self):
        return f"<Document(id={self.id}, title={self.title})>"