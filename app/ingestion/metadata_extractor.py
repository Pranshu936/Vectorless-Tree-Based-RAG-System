# app/ingestion/metadata_extractor.py

import re
from collections import Counter
from typing import Dict, List


class MetadataExtractor:
    """
    Extracts useful metadata from document text.
    """

    STOPWORDS = {
        "the", "is", "at", "which", "on", "and", "a", "an",
        "of", "to", "in", "for", "with", "by", "as", "that"
    }

    def extract(self, content: str) -> Dict:
        """
        Extracts metadata including:
        - keyword frequency
        - approximate document type
        - section count
        """
        tokens = self._tokenize(content)
        keywords = self._top_keywords(tokens)
        doc_type = self._detect_document_type(content)
        section_count = self._count_sections(content)

        return {
            "top_keywords": keywords,
            "document_type": doc_type,
            "section_count": section_count,
        }

    # =====================================
    # Internal Helpers
    # =====================================

    def _tokenize(self, text: str) -> List[str]:
        words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())
        return [w for w in words if w not in self.STOPWORDS]

    def _top_keywords(self, tokens: List[str], top_n: int = 10) -> List[str]:
        counter = Counter(tokens)
        return [word for word, _ in counter.most_common(top_n)]

    def _detect_document_type(self, content: str) -> str:
        """
        Very basic heuristic detection.
        Can later replace with ML classification.
        """
        lowered = content.lower()

        if "agreement" in lowered or "clause" in lowered:
            return "legal"

        if "invoice" in lowered or "payment" in lowered:
            return "financial"

        if "error" in lowered or "exception" in lowered:
            return "log"

        if "introduction" in lowered and "conclusion" in lowered:
            return "report"

        return "general"

    def _count_sections(self, content: str) -> int:
        matches = re.findall(r"^(\d+(\.\d+)*\s+.+)$", content, re.MULTILINE)
        return len(matches)