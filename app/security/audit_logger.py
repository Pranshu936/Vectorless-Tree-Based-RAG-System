# app/security/audit_logger.py

from datetime import datetime
from app.core.logging import get_logger


class AuditLogger:
    """
    Logs security-relevant and query-related events.
    """

    def __init__(self):
        self.logger = get_logger("audit")

    # =====================================
    # Query Success
    # =====================================

    def log_query(
        self,
        tenant_id,
        query: str,
        latency_ms: float,
        confidence_score: float
    ):
        self.logger.info(
            {
                "event": "query_executed",
                "timestamp": datetime.utcnow().isoformat(),
                "tenant_id": str(tenant_id),
                "latency_ms": latency_ms,
                "confidence_score": confidence_score,
                "query_preview": query[:200]
            }
        )

    # =====================================
    # Prompt Injection Blocked
    # =====================================

    def log_prompt_block(
        self,
        tenant_id,
        query: str,
        reason: str
    ):
        self.logger.warning(
            {
                "event": "prompt_blocked",
                "timestamp": datetime.utcnow().isoformat(),
                "tenant_id": str(tenant_id),
                "reason": reason,
                "query_preview": query[:200]
            }
        )

    # =====================================
    # Access Violation
    # =====================================

    def log_access_violation(
        self,
        tenant_id,
        resource_id,
        reason: str
    ):
        self.logger.error(
            {
                "event": "access_violation",
                "timestamp": datetime.utcnow().isoformat(),
                "tenant_id": str(tenant_id),
                "resource_id": str(resource_id),
                "reason": reason
            }
        )

    # =====================================
    # Validation Failure
    # =====================================

    def log_validation_failure(
        self,
        tenant_id,
        reason: str
    ):
        self.logger.warning(
            {
                "event": "validation_failure",
                "timestamp": datetime.utcnow().isoformat(),
                "tenant_id": str(tenant_id),
                "reason": reason
            }
        )