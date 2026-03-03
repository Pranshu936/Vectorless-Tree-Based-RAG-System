# app/reasoning/query_rewriter.py

from typing import List
from app.config import settings


class QueryRewriter:
    """
    Generates query reformulations for RAG-Fusion.
    """

    def __init__(self, llm_client=None):
        self.llm = llm_client

    async def rewrite(self, query: str) -> List[str]:
        """
        Returns list of reformulated queries.
        """

        reformulations = [query]

        # Simple rule-based variations
        reformulations.extend(self._rule_based_variations(query))

        # Optional LLM-based reformulation
        if self.llm and settings.ENABLE_RAG_FUSION:
            try:
                llm_variations = await self._llm_rewrite(query)
                reformulations.extend(llm_variations)
            except Exception:
                pass  # fallback silently

        # Remove duplicates
        unique = list(dict.fromkeys(reformulations))

        return unique[:settings.NUM_QUERY_REFORMS]

    # =====================================
    # Rule-Based Reformulations
    # =====================================

    def _rule_based_variations(self, query: str) -> List[str]:
        variations = []

        if "why" in query.lower():
            variations.append(query.lower().replace("why", "cause of"))
            variations.append(query.lower().replace("why", "reason for"))

        if "compare" in query.lower():
            variations.append(query.lower().replace("compare", "difference between"))

        if "impact" in query.lower():
            variations.append(query.lower().replace("impact", "effect of"))

        return variations

    # =====================================
    # LLM-Based Reformulation
    # =====================================

    async def _llm_rewrite(self, query: str) -> List[str]:
        prompt = f"""
Generate 3 alternative search queries for the following question.
Keep them concise.

Original Query:
{query}

Return JSON:
{{
  "queries": ["q1", "q2", "q3"]
}}
"""

        response = await self.llm.generate(prompt)

        import json
        parsed = json.loads(response)

        return parsed.get("queries", [])