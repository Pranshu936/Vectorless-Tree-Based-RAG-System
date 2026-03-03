# app/core/exceptions.py

from fastapi import HTTPException
from typing import Optional


class AppException(HTTPException):
    """
    Base application exception.
    """

    def __init__(
        self,
        status_code: int,
        message: str,
        details: Optional[str] = None,
    ):
        super().__init__(
            status_code=status_code,
            detail={
                "error": message,
                "details": details,
            },
        )


# ==========================================
# Database Errors
# ==========================================

class DatabaseException(AppException):
    def __init__(self, details: Optional[str] = None):
        super().__init__(
            status_code=500,
            message="Database operation failed.",
            details=details,
        )


# ==========================================
# Retrieval Errors
# ==========================================

class RetrievalException(AppException):
    def __init__(self, details: Optional[str] = None):
        super().__init__(
            status_code=500,
            message="Retrieval process failed.",
            details=details,
        )


# ==========================================
# Security Errors
# ==========================================

class SecurityException(AppException):
    def __init__(self, details: Optional[str] = None):
        super().__init__(
            status_code=403,
            message="Security validation failed.",
            details=details,
        )


# ==========================================
# Not Found
# ==========================================

class NotFoundException(AppException):
    def __init__(self, details: Optional[str] = None):
        super().__init__(
            status_code=404,
            message="Resource not found.",
            details=details,
        )


# ==========================================
# Validation Errors
# ==========================================

class ValidationException(AppException):
    def __init__(self, details: Optional[str] = None):
        super().__init__(
            status_code=400,
            message="Invalid input.",
            details=details,
        )