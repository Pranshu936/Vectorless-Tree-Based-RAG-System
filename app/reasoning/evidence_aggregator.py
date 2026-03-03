# app/reasoning/evidence_aggregator.py

from typing import List, Dict


class EvidenceAggregator:
    """
    Combines retrieved sections into structured context
    for final LLM answer generation.
    """

    def __init__(self, max_chars_per_section: int = 1500):
        self.max_chars_per_section = max_chars_per_section

    # =====================================
    # Aggregate Evidence
    # =====================================

    def aggregate(
        self,
        retrieved_sections: List[Dict]
    ) -> str:
        """
        retrieved_sections:
            [
                {
                    "id": ...,
                    "title": ...,
                    "content": ...,
                    "rank": ...
                }
            ]
        """

        if not retrieved_sections:
            return ""

        context_blocks = []

        for idx, section in enumerate(retrieved_sections, start=1):
            trimmed_content = section["content"][:self.max_chars_per_section]

            block = (
                f"Section {idx}:\n"
                f"Title: {section['title']}\n"
                f"Content:\n{trimmed_content}\n"
            )

            context_blocks.append(block)

        return "\n---\n".join(context_blocks)

    # =====================================
    # Deduplicate Sections
    # =====================================

    def deduplicate(
        self,
        sections: List[Dict]
    ) -> List[Dict]:
        """
        Removes duplicate sections by ID.
        """

        seen = set()
        unique_sections = []

        for section in sections:
            sid = str(section["id"])
            if sid not in seen:
                seen.add(sid)
                unique_sections.append(section)

        return unique_sections