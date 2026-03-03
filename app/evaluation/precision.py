# app/evaluation/precision.py

from typing import List


class PrecisionEvaluator:
    """
    Computes Precision metrics for retrieval evaluation.
    """

    # =====================================
    # Precision@K
    # =====================================

    def precision_at_k(
        self,
        retrieved_ids: List[str],
        relevant_ids: List[str],
        k: int
    ) -> float:
        """
        retrieved_ids: ordered list of retrieved document/node IDs
        relevant_ids: ground truth relevant IDs
        k: cutoff

        Returns Precision@K
        """

        if k <= 0:
            return 0.0

        retrieved_at_k = retrieved_ids[:k]

        if not retrieved_at_k:
            return 0.0

        relevant_set = set(str(r) for r in relevant_ids)

        true_positives = sum(
            1 for rid in retrieved_at_k
            if str(rid) in relevant_set
        )

        return true_positives / k

    # =====================================
    # Overall Precision
    # =====================================

    def precision(
        self,
        retrieved_ids: List[str],
        relevant_ids: List[str]
    ) -> float:
        """
        Precision = TP / Retrieved
        """

        if not retrieved_ids:
            return 0.0

        relevant_set = set(str(r) for r in relevant_ids)

        true_positives = sum(
            1 for rid in retrieved_ids
            if str(rid) in relevant_set
        )

        return true_positives / len(retrieved_ids)