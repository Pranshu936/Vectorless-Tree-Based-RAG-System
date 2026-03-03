# app/evaluation/mrr.py

from typing import List


class MRREvaluator:
    """
    Computes Mean Reciprocal Rank (MRR).
    """

    # =====================================
    # Reciprocal Rank (Single Query)
    # =====================================

    def reciprocal_rank(
        self,
        retrieved_ids: List[str],
        relevant_ids: List[str]
    ) -> float:
        """
        Returns reciprocal rank for a single query.
        RR = 1 / rank of first relevant item
        """

        relevant_set = set(str(r) for r in relevant_ids)

        for index, rid in enumerate(retrieved_ids):
            if str(rid) in relevant_set:
                return 1.0 / (index + 1)

        return 0.0

    # =====================================
    # Mean Reciprocal Rank (Multiple Queries)
    # =====================================

    def mean_reciprocal_rank(
        self,
        all_retrieved: List[List[str]],
        all_relevant: List[List[str]]
    ) -> float:
        """
        all_retrieved: list of retrieved lists (per query)
        all_relevant: list of relevant lists (per query)
        """

        if not all_retrieved:
            return 0.0

        total_rr = 0.0
        query_count = len(all_retrieved)

        for retrieved, relevant in zip(all_retrieved, all_relevant):
            total_rr += self.reciprocal_rank(retrieved, relevant)

        return total_rr / query_count