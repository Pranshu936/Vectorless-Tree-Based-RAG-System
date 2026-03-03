# app/security/input_validator.py

from app.config import settings
from app.core.exceptions import ValidationException


class InputValidator:
    """
    Validates query input and runtime override options.
    """

    MAX_TOP_K = 20
    MAX_TREE_DEPTH = 5

    # =====================================
    # Validate Query
    # =====================================

    def validate_query(self, query: str):
        if not query or not query.strip():
            raise ValidationException(details="Query cannot be empty.")

        if len(query) > settings.MAX_QUERY_LENGTH:
            raise ValidationException(
                details="Query exceeds maximum allowed length."
            )

        return True

    # =====================================
    # Validate Options
    # =====================================

    def validate_options(self, options):
        if not options:
            return

        # top_k validation
        if options.top_k is not None:
            if options.top_k <= 0 or options.top_k > self.MAX_TOP_K:
                raise ValidationException(
                    details=f"top_k must be between 1 and {self.MAX_TOP_K}."
                )

        # max_tree_depth validation
        if options.max_tree_depth is not None:
            if (
                options.max_tree_depth <= 0
                or options.max_tree_depth > self.MAX_TREE_DEPTH
            ):
                raise ValidationException(
                    details=f"max_tree_depth must be between 1 and {self.MAX_TREE_DEPTH}."
                )

        # enable_fusion should be boolean if provided
        if options.enable_fusion is not None:
            if not isinstance(options.enable_fusion, bool):
                raise ValidationException(
                    details="enable_fusion must be a boolean value."
                )

        return True