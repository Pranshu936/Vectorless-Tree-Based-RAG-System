# app/tree_index/tree_builder.py

from typing import List, Dict
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.tree_node import TreeNode
from uuid import uuid4


class TreeBuilder:
    """
    Builds hierarchical tree nodes from parsed document sections.
    """

    async def build_and_store(
        self,
        db: AsyncSession,
        document_id,
        sections: List[Dict]
    ):
        """
        Builds hierarchical structure and inserts into DB.
        """

        parent_stack = []  # stack to maintain parent hierarchy
        order_index = 0

        for section in sections:
            level = section["level"]

            # Adjust stack to current level
            while parent_stack and parent_stack[-1]["level"] >= level:
                parent_stack.pop()

            parent_id = parent_stack[-1]["id"] if parent_stack else None

            node_id = uuid4()

            node = TreeNode(
                id=node_id,
                document_id=document_id,
                parent_id=parent_id,
                title=section["title"],
                level=level,
                order_index=order_index,
                content=section["content"],
            )

            db.add(node)

            # Push current node to stack
            parent_stack.append({
                "id": node_id,
                "level": level
            })

            order_index += 1

        await db.commit()

    async def fetch_tree(
        self,
        db: AsyncSession,
        document_id
    ):
        """
        Fetch all tree nodes for a document.
        Returns flat list (hierarchy reconstruction done elsewhere).
        """
        from sqlalchemy import select

        result = await db.execute(
            select(TreeNode)
            .where(TreeNode.document_id == document_id)
            .order_by(TreeNode.order_index)
        )

        return result.scalars().all()