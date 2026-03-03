# app/models/tenant.py

from sqlalchemy import (
    Column,
    String,
    DateTime,
    Boolean,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid

from app.core.database import Base


class Tenant(Base):
    __tablename__ = "tenants"

    # =====================================
    # Primary Key
    # =====================================
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    # =====================================
    # Basic Information
    # =====================================
    name = Column(String(255), nullable=False, unique=True)

    # =====================================
    # Status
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
        return f"<Tenant(id={self.id}, name={self.name})>"