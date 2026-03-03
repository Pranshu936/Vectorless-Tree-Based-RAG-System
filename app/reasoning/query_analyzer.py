# app/reasoning/query_analyzer.py

import re
from typing import Dict, List


class QueryAnalyzer:
    """
    Analyzes user query to extract:
    - keywords
    - intent type
    - complexity signal
    """

    STOPWORDS = {
        "the", "is", "at", "which", "on", "and", "a", "an",
        "of", "to", "in", "for", "with", "by", "as", "that",
        "why", "what", "how", "when", "where"
    }

    def analyze(self, query: str) -> Dict:
        """
        Returns structured analysis:
        {
            "keywords": [...],
            "intent": "...",
            "is_complex": bool
        }
        """

        normalized = query.strip().lower()

        keywords = self._extract_keywords(normalized)
        intent = self._detect_intent(normalized)
        is_complex = self._detect_complexity(normalized)

        return {
            "keywords": keywords,
            "intent": intent,
            "is_complex": is_complex
        }

    # =====================================
    # Internal Helpers
    # =====================================

    def _extract_keywords(self, query: str) -> List[str]:
        tokens = re.findall(r"\b[a-zA-Z0-9]{3,}\b", query)
        return [t for t in tokens if t not in self.STOPWORDS]

    def _detect_intent(self, query: str) -> str:
        if "why" in query:
            return "root_cause"

        if "compare" in query or "difference" in query:
            return "comparison"

        if "list" in query or "show" in query:
            return "listing"

        if "how many" in query or "count" in query:
            return "quantitative"

        return "general"

    def _detect_complexity(self, query: str) -> bool:
        """
        Heuristic complexity detection.
        If query implies reasoning across sections,
        enable deeper navigation.
        """

        complexity_keywords = [
            "why",
            "compare",
            "impact",
            "cause",
            "trend",
            "analysis",
            "explain"
        ]

        return any(word in query for word in complexity_keywords)