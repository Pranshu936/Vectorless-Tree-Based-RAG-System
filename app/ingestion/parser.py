# app/ingestion/parser.py

import re
from typing import List, Dict


class DocumentParser:
    """
    Responsible for parsing raw document text
    and extracting structured sections.
    """

    HEADING_PATTERN = re.compile(r"^(#+\s.*|(\d+(\.\d+)*\s+.+))$", re.MULTILINE)

    def parse(self, content: str) -> List[Dict]:
        """
        Parses document content and extracts hierarchical sections.

        Returns:
            List of dicts:
            [
                {
                    "title": "1. Introduction",
                    "level": 1,
                    "content": "Section text..."
                }
            ]
        """
        sections = []
        matches = list(self.HEADING_PATTERN.finditer(content))

        if not matches:
            # No headings detected, treat entire document as single section
            return [
                {
                    "title": "Document",
                    "level": 1,
                    "content": content.strip(),
                }
            ]

        for i, match in enumerate(matches):
            start = match.end()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(content)

            heading_text = match.group().strip()
            level = self._infer_level(heading_text)

            section_content = content[start:end].strip()

            sections.append({
                "title": heading_text,
                "level": level,
                "content": section_content
            })

        return sections

    def _infer_level(self, heading: str) -> int:
        """
        Determines heading level based on:
        - Markdown style (#, ##, ###)
        - Numbered headings (1., 1.1, 1.1.1)
        """
        if heading.startswith("#"):
            return heading.count("#")

        number_match = re.match(r"^(\d+(\.\d+)*)", heading)
        if number_match:
            return number_match.group(1).count(".") + 1

        return 1