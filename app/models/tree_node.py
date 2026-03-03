# app/models/tree_node.py

from sqlalchemy import (
    Column,
    String,
    Text,
    DateTime,
    ForeignKey,
    Integer,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid

from app.core.database import Base


class TreeNode(Base):
    __tablename__ = "tree_nodes"

    # =====================================
    # Primary Key
    # =====================================
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    # =====================================
    # Relationship to Document
    # =====================================
    document_id = Column(
        UUID(as_uuid=True),
        ForeignKey("documents.id", ondelete="CASCADE"),
        nullable=False,
    )

    # =====================================
    # Parent Node (Self-Referential)
    # =====================================
    parent_id = Column(
        UUID(as_uuid=True),
        ForeignKey("tree_nodes.id", ondelete="CASCADE"),
        nullable=True,
    )

    # =====================================
    # Structural Information
    # =====================================
    title = Column(String(255), nullable=False)
    level = Column(Integer, nullable=False)  # Depth level in tree (1,2,3...)
    order_index = Column(Integer, nullable=False, default=0)

    # =====================================
    # Content for this node
    # =====================================
    content = Column(Text, nullable=True)

    # =====================================
    # Timestamps
    # =====================================
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    # =====================================
    # Relationships
    # =====================================
    children = relationship(
        "TreeNode",
        cascade="all, delete",
        backref="parent",
        remote_side=[id],
    )

    def __repr__(self):
        return f"<TreeNode(id={self.id}, title={self.title}, level={self.level})>"