# app/evaluation/recall.py

from typing import List


class RecallEvaluator:
    """
    Computes Recall metrics for retrieval evaluation.
    """

    # =====================================
    # Recall@K
    # =====================================

    def recall_at_k(
        self,
        retrieved_ids: List[str],
        relevant_ids: List[str],
        k: int
    ) -> float:
        """
        Recall@K = TP / Total Relevant
        """

        if not relevant_ids:
            return 0.0

        retrieved_at_k = retrieved_ids[:k]
        relevant_set = set(str(r) for r in relevant_ids)

        true_positives = sum(
            1 for rid in retrieved_at_k
            if str(rid) in relevant_set
        )

        return true_positives / len(relevant_set)

    # =====================================
    # Overall Recall
    # =====================================

    def recall(
        self,
        retrieved_ids: List[str],
        relevant_ids: List[str]
    ) -> float:
        """
        Recall = TP / Total Relevant
        """

        if not relevant_ids:
            return 0.0

        relevant_set = set(str(r) for r in relevant_ids)

        true_positives = sum(
            1 for rid in retrieved_ids
            if str(rid) in relevant_set
        )

        return true_positives / len(relevant_set)