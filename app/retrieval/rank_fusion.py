# app/retrieval/rank_fusion.py

from typing import List, Dict
from collections import defaultdict


class RankFusion:
    """
    Implements Reciprocal Rank Fusion (RRF)
    for merging multiple ranked retrieval results.
    """

    def __init__(self, k: int = 60):
        """
        k is a constant used in RRF formula.
        Larger k reduces impact of lower-ranked items.
        """
        self.k = k

    # =====================================
    # Reciprocal Rank Fusion
    # =====================================

    def fuse(self, ranked_lists: List[List[Dict]]) -> List[Dict]:
        """
        ranked_lists:
            [
              [ {id, title, content, rank}, ... ],   # result for query 1
              [ {id, title, content, rank}, ... ],   # result for query 2
              ...
            ]
        """

        fused_scores = defaultdict(float)
        metadata_store = {}

        for result_list in ranked_lists:
            for rank_position, item in enumerate(result_list):
                doc_id = str(item["id"])

                # RRF formula
                fused_scores[doc_id] += 1.0 / (self.k + rank_position + 1)

                # Store metadata (first occurrence)
                if doc_id not in metadata_store:
                    metadata_store[doc_id] = item

        # Convert to sorted list
        fused_results = sorted(
            fused_scores.items(),
            key=lambda x: x[1],
            reverse=True
        )

        final_results = []

        for doc_id, score in fused_results:
            item = metadata_store[doc_id]
            final_results.append({
                "id": item["id"],
                "title": item["title"],
                "content": item["content"],
                "fusion_score": score
            })

        return final_results