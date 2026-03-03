# app/tree_index/tree_navigator.py

import json
from typing import List
from app.schemas.tree_schema import TreeNodeSchema, TreeSelectionResponse
from app.config import settings
from app.core.exceptions import RetrievalException


class TreeNavigator:
    """
    Uses LLM reasoning to select relevant tree nodes
    based on query and hierarchical structure.
    """

    def __init__(self, llm_client):
        self.llm = llm_client

    async def select_relevant_nodes(
        self,
        query: str,
        tree: List[TreeNodeSchema],
        max_depth: int = None
    ) -> TreeSelectionResponse:

        if max_depth is None:
            max_depth = settings.MAX_TREE_DEPTH

        # Limit tree depth for navigation
        pruned_tree = self._prune_tree(tree, max_depth)

        prompt = self._build_prompt(query, pruned_tree)

        try:
            response_text = await self.llm.generate(prompt)

            parsed = json.loads(response_text)

            return TreeSelectionResponse(
                selected_node_ids=parsed.get("selected_node_ids", []),
                reasoning=parsed.get("reasoning")
            )

        except Exception as e:
            raise RetrievalException(
                details=f"Tree navigation failed: {str(e)}"
            )

    # =====================================
    # Internal Helpers
    # =====================================

    def _prune_tree(
        self,
        tree: List[TreeNodeSchema],
        max_depth: int
    ) -> List[TreeNodeSchema]:
        """
        Limits tree depth to reduce LLM token usage.
        """

        def prune(node, current_level):
            if current_level >= max_depth:
                node.children = []
            else:
                if node.children:
                    for child in node.children:
                        prune(child, current_level + 1)

        for root in tree:
            prune(root, 1)

        return tree

    def _build_prompt(
        self,
        query: str,
        tree: List[TreeNodeSchema]
    ) -> str:
        """
        Builds structured prompt for LLM-based tree navigation.
        """

        tree_json = json.dumps(
            [node.model_dump() for node in tree],
            indent=2
        )

        prompt = f"""
You are a document navigation assistant.

User Query:
{query}

Document Structure (JSON Tree):
{tree_json}

Instructions:
- Select the most relevant node IDs that help answer the query.
- Only return JSON.
- Format:
{{
  "selected_node_ids": ["uuid1", "uuid2"],
  "reasoning": "Brief explanation"
}}

Respond ONLY with valid JSON.
"""
        return prompt.strip()