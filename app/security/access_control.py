# app/security/access_control.py

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from app.models.document import Document
from app.models.tree_node import TreeNode
from app.core.exceptions import SecurityException, NotFoundException


class AccessControl:
    """
    Enforces tenant-level isolation and resource validation.
    """

    # =====================================
    # Validate Tenant Access to Document
    # =====================================

    async def validate_document_access(
        self,
        db: AsyncSession,
        tenant_id,
        document_id
    ):
        result = await db.execute(
            select(Document).where(
                Document.id == document_id,
                Document.tenant_id == tenant_id,
                Document.is_active == True
            )
        )

        document = result.scalar_one_or_none()

        if not document:
            raise SecurityException(
                details="Access denied or document not found."
            )

        return document

    # =====================================
    # Validate Node Access
    # =====================================

    async def validate_node_access(
        self,
        db: AsyncSession,
        tenant_id,
        node_ids: List[str]
    ):
        """
        Ensures nodes belong to tenant documents.
        """

        result = await db.execute(
            select(TreeNode.id)
            .join(Document, TreeNode.document_id == Document.id)
            .where(
                TreeNode.id.in_(node_ids),
                Document.tenant_id == tenant_id,
                Document.is_active == True
            )
        )

        valid_nodes = {str(row[0]) for row in result.all()}

        for node_id in node_ids:
            if str(node_id) not in valid_nodes:
                raise SecurityException(
                    details=f"Unauthorized access to node {node_id}"
                )

        return True

    # =====================================
    # Validate Tenant Exists
    # =====================================

    async def validate_tenant_exists(
        self,
        db: AsyncSession,
        tenant_id
    ):
        from app.models.tenant import Tenant

        result = await db.execute(
            select(Tenant).where(
                Tenant.id == tenant_id,
                Tenant.is_active == True
            )
        )

        tenant = result.scalar_one_or_none()

        if not tenant:
            raise NotFoundException(
                details="Tenant not found or inactive."
            )

        return tenant