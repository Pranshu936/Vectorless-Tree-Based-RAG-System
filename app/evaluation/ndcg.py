# app/evaluation/ndcg.py

import math
from typing import List, Dict


class NDCGEvaluator:
    """
    Computes NDCG (Normalized Discounted Cumulative Gain).
    Supports graded relevance.
    """

    # =====================================
    # DCG
    # =====================================

    def dcg(
        self,
        retrieved_ids: List[str],
        relevance_dict: Dict[str, float],
        k: int
    ) -> float:
        """
        relevance_dict: {doc_id: relevance_score}
        k: cutoff
        """

        dcg_score = 0.0

        for i, doc_id in enumerate(retrieved_ids[:k]):
            rel = relevance_dict.get(str(doc_id), 0.0)

            # Discounted gain formula
            dcg_score += (2**rel - 1) / math.log2(i + 2)

        return dcg_score

    # =====================================
    # IDCG (Ideal DCG)
    # =====================================

    def idcg(
        self,
        relevance_dict: Dict[str, float],
        k: int
    ) -> float:
        """
        Ideal ranking DCG.
        """

        sorted_rels = sorted(
            relevance_dict.values(),
            reverse=True
        )

        ideal_score = 0.0

        for i, rel in enumerate(sorted_rels[:k]):
            ideal_score += (2**rel - 1) / math.log2(i + 2)

        return ideal_score

    # =====================================
    # NDCG@K
    # =====================================

    def ndcg_at_k(
        self,
        retrieved_ids: List[str],
        relevance_dict: Dict[str, float],
        k: int
    ) -> float:
        """
        Returns NDCG@K
        """

        dcg_val = self.dcg(retrieved_ids, relevance_dict, k)
        idcg_val = self.idcg(relevance_dict, k)

        if idcg_val == 0:
            return 0.0

        return dcg_val / idcg_val