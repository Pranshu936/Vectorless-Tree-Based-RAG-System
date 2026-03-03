# app/tree_index/tree_serializer.py

from typing import List, Dict
from app.models.tree_node import TreeNode
from app.schemas.tree_schema import TreeNodeSchema


class TreeSerializer:
    """
    Converts flat TreeNode ORM objects into nested hierarchical structure.
    """

    def build_nested_tree(self, nodes: List[TreeNode]) -> List[TreeNodeSchema]:
        """
        Converts flat list into nested structure.
        Returns list of root-level TreeNodeSchema objects.
        """

        node_map: Dict[str, TreeNodeSchema] = {}
        roots: List[TreeNodeSchema] = []

        # Step 1: Create schema objects
        for node in nodes:
            node_schema = TreeNodeSchema(
                id=node.id,
                title=node.title,
                level=node.level,
                order_index=node.order_index,
                children=[]
            )
            node_map[str(node.id)] = node_schema

        # Step 2: Attach children to parents
        for node in nodes:
            node_schema = node_map[str(node.id)]

            if node.parent_id:
                parent_schema = node_map.get(str(node.parent_id))
                if parent_schema:
                    parent_schema.children.append(node_schema)
            else:
                roots.append(node_schema)

        # Step 3: Sort children by order_index
        for node_schema in node_map.values():
            if node_schema.children:
                node_schema.children.sort(key=lambda x: x.order_index)

        # Sort root nodes
        roots.sort(key=lambda x: x.order_index)

        return roots