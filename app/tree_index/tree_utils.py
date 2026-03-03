# app/tree_index/tree_utils.py

from typing import List
from app.schemas.tree_schema import TreeNodeSchema


class TreeUtils:
    """
    Utility functions for working with hierarchical tree structures.
    """

    # =====================================
    # Flatten Tree
    # =====================================

    def flatten_tree(
        self,
        tree: List[TreeNodeSchema]
    ) -> List[TreeNodeSchema]:
        """
        Converts nested tree into flat list.
        """

        flat_nodes = []

        def traverse(node: TreeNodeSchema):
            flat_nodes.append(node)
            if node.children:
                for child in node.children:
                    traverse(child)

        for root in tree:
            traverse(root)

        return flat_nodes

    # =====================================
    # Find Node By ID
    # =====================================

    def find_node(
        self,
        tree: List[TreeNodeSchema],
        node_id
    ) -> TreeNodeSchema | None:
        """
        Searches for a node by ID.
        """

        flat = self.flatten_tree(tree)

        for node in flat:
            if str(node.id) == str(node_id):
                return node

        return None

    # =====================================
    # Extract Subtree
    # =====================================

    def extract_subtree(
        self,
        tree: List[TreeNodeSchema],
        selected_ids: List[str]
    ) -> List[TreeNodeSchema]:
        """
        Returns subtree containing selected nodes only.
        """

        result = []

        flat = self.flatten_tree(tree)

        id_set = set(str(i) for i in selected_ids)

        for node in flat:
            if str(node.id) in id_set:
                result.append(node)

        return result

    # =====================================
    # Compute Max Depth
    # =====================================

    def get_max_depth(
        self,
        tree: List[TreeNodeSchema]
    ) -> int:
        """
        Returns maximum depth of tree.
        """

        max_depth = 0

        def traverse(node: TreeNodeSchema, depth: int):
            nonlocal max_depth
            max_depth = max(max_depth, depth)

            if node.children:
                for child in node.children:
                    traverse(child, depth + 1)

        for root in tree:
            traverse(root, 1)

        return max_depth