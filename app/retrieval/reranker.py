# app/retrieval/reranker.py

import json
from typing import List, Dict
from app.core.exceptions import RetrievalException


class LLMReRanker:
    """
    Uses LLM to re-rank retrieved results based on semantic relevance.
    """

    def __init__(self, llm_client):
        self.llm = llm_client

    async def rerank(
        self,
        query: str,
        candidates: List[Dict],
        top_k: int = 5
    ) -> List[Dict]:
        """
        candidates:
            [
                {"id": ..., "title": ..., "content": ...},
                ...
            ]
        """

        if not candidates:
            return []

        prompt = self._build_prompt(query, candidates)

        try:
            response_text = await self.llm.generate(prompt)
            parsed = json.loads(response_text)

            ranked_ids = parsed.get("ranked_ids", [])

            # Preserve original metadata but reorder
            id_to_item = {str(item["id"]): item for item in candidates}

            reranked = [
                id_to_item[rid]
                for rid in ranked_ids
                if rid in id_to_item
            ]

            return reranked[:top_k]

        except Exception as e:
            raise RetrievalException(
                details=f"Re-ranking failed: {str(e)}"
            )

    # =====================================
    # Prompt Builder
    # =====================================

    def _build_prompt(self, query: str, candidates: List[Dict]) -> str:
        simplified = [
            {
                "id": str(item["id"]),
                "title": item["title"],
                "content_preview": item["content"][:500]
            }
            for item in candidates
        ]

        prompt = f"""
You are a document relevance ranking assistant.

User Query:
{query}

Candidate Sections:
{json.dumps(simplified, indent=2)}

Instructions:
- Rank the sections by relevance to the query.
- Return ONLY JSON in this format:
{{
  "ranked_ids": ["id1", "id2", "id3"]
}}

Respond ONLY with valid JSON.
"""
        return prompt.strip()