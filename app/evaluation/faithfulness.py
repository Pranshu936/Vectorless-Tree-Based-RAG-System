# app/evaluation/faithfulness.py

import re
from typing import List, Dict


class FaithfulnessEvaluator:
    """
    Evaluates whether the generated answer is grounded
    in retrieved context.
    """

    # =====================================
    # Basic Lexical Overlap Faithfulness
    # =====================================

    def lexical_faithfulness(
        self,
        answer: str,
        retrieved_sections: List[Dict]
    ) -> float:
        """
        Measures lexical overlap between answer and context.
        Returns value between 0.0 and 1.0
        """

        if not answer or not retrieved_sections:
            return 0.0

        context_text = " ".join(
            section.get("content", "")
            for section in retrieved_sections
        ).lower()

        answer_tokens = self._tokenize(answer)
        if not answer_tokens:
            return 0.0

        overlap_count = sum(
            1 for token in answer_tokens
            if token in context_text
        )

        return overlap_count / len(answer_tokens)

    # =====================================
    # Simple Hallucination Check
    # =====================================

    def hallucination_flag(
        self,
        answer: str,
        retrieved_sections: List[Dict],
        threshold: float = 0.5
    ) -> bool:
        """
        Returns True if likely hallucinated.
        """

        score = self.lexical_faithfulness(answer, retrieved_sections)

        return score < threshold

    # =====================================
    # Tokenization
    # =====================================

    def _tokenize(self, text: str):
        return re.findall(r"\b[a-zA-Z0-9]{3,}\b", text.lower())