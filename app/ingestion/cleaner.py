# app/ingestion/cleaner.py

import re
import unicodedata


class DocumentCleaner:
    """
    Cleans raw document text before parsing.
    """

    def clean(self, content: str) -> str:
        """
        Main cleaning pipeline.
        """
        content = self._normalize_unicode(content)
        content = self._remove_control_characters(content)
        content = self._normalize_whitespace(content)
        content = self._remove_excess_newlines(content)

        return content.strip()

    # =====================================
    # Internal Cleaning Steps
    # =====================================

    def _normalize_unicode(self, text: str) -> str:
        """
        Normalize unicode characters.
        """
        return unicodedata.normalize("NFKC", text)

    def _remove_control_characters(self, text: str) -> str:
        """
        Remove invisible control characters.
        """
        return re.sub(r"[\x00-\x1F\x7F]", "", text)

    def _normalize_whitespace(self, text: str) -> str:
        """
        Replace multiple spaces/tabs with single space.
        """
        return re.sub(r"[ \t]+", " ", text)

    def _remove_excess_newlines(self, text: str) -> str:
        """
        Collapse excessive blank lines.
        """
        return re.sub(r"\n{3,}", "\n\n", text)