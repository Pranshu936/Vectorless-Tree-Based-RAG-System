# app/models/query_log.py

from sqlalchemy import (
    Column,
    Text,
    DateTime,
    Float,
    ForeignKey,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid

from app.core.database import Base


class QueryLog(Base):
    __tablename__ = "query_logs"

    # =====================================
    # Primary Key
    # =====================================
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    # =====================================
    # Multi-Tenant Reference
    # =====================================
    tenant_id = Column(UUID(as_uuid=True), nullable=False)

    # =====================================
    # Original User Query
    # =====================================
    query_text = Column(Text, nullable=False)

    # =====================================
    # Retrieved Tree Node IDs (JSON string)
    # =====================================
    retrieved_node_ids = Column(Text, nullable=True)

    # =====================================
    # Final Answer Generated
    # =====================================
    answer = Column(Text, nullable=True)

    # =====================================
    # Confidence Score (0.0 - 1.0)
    # =====================================
    confidence_score = Column(Float, nullable=True)

    # =====================================
    # Latency (in milliseconds)
    # =====================================
    latency_ms = Column(Float, nullable=True)

    # =====================================
    # Timestamp
    # =====================================
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    def __repr__(self):
        return f"<QueryLog(id={self.id}, tenant_id={self.tenant_id})>"