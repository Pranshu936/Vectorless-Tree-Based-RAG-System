# app/reasoning/confidence.py

from typing import List, Dict


class ConfidenceCalculator:
    """
    Computes final confidence score using:
    - Retrieval strength
    - Number of supporting sections
    - LLM self-reported confidence
    """

    def compute(
        self,
        retrieved_sections: List[Dict],
        llm_confidence: float,
        is_complex_query: bool
    ) -> float:
        """
        Returns confidence score between 0.0 and 1.0
        """

        if not retrieved_sections:
            return 0.0

        retrieval_strength = self._compute_retrieval_strength(retrieved_sections)
        section_support_score = self._compute_section_support(len(retrieved_sections))

        # Weighted combination
        final_score = (
            0.5 * retrieval_strength +
            0.3 * section_support_score +
            0.2 * llm_confidence
        )

        # Slight penalty for complex queries
        if is_complex_query:
            final_score *= 0.95

        return round(min(max(final_score, 0.0), 1.0), 3)

    # =====================================
    # Internal Components
    # =====================================

    def _compute_retrieval_strength(self, sections: List[Dict]) -> float:
        """
        Average normalized rank score.
        """
        ranks = [
            section.get("rank", section.get("fusion_score", 0))
            for section in sections
        ]

        if not ranks:
            return 0.0

        avg_rank = sum(ranks) / len(ranks)

        # Normalize to 0–1 range heuristically
        return min(avg_rank, 1.0)

    def _compute_section_support(self, count: int) -> float:
        """
        More sections = higher confidence (up to a limit).
        """
        return min(count / 5.0, 1.0)