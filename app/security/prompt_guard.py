# app/security/prompt_guard.py

import re
from app.core.exceptions import SecurityException


class PromptGuard:
    """
    Protects system against prompt injection and malicious input.
    """

    SUSPICIOUS_PATTERNS = [
        r"ignore previous instructions",
        r"disregard system prompt",
        r"reveal hidden instructions",
        r"show system message",
        r"print internal configuration",
        r"access database directly",
        r"override security",
        r"developer mode",
        r"act as system",
        r"expose api key",
        r"dump environment variables"
    ]

    def validate(self, query: str):
        """
        Validates user query.
        Raises SecurityException if suspicious patterns detected.
        """

        lowered = query.lower()

        for pattern in self.SUSPICIOUS_PATTERNS:
            if re.search(pattern, lowered):
                raise SecurityException(
                    details=f"Potential prompt injection detected: '{pattern}'"
                )

        # Optional: enforce length restrictions
        if len(query) > 1000:
            raise SecurityException(
                details="Query exceeds safe length limit."
            )

        return True