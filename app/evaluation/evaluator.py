# app/evaluation/evaluator.py

from typing import List, Dict

from app.evaluation.precision import PrecisionEvaluator
from app.evaluation.recall import RecallEvaluator
from app.evaluation.mrr import MRREvaluator
from app.evaluation.ndcg import NDCGEvaluator
from app.evaluation.faithfulness import FaithfulnessEvaluator


class RAGEvaluator:
    """
    Unified evaluator for retrieval + generation quality.
    """

    def __init__(self):
        self.precision_eval = PrecisionEvaluator()
        self.recall_eval = RecallEvaluator()
        self.mrr_eval = MRREvaluator()
        self.ndcg_eval = NDCGEvaluator()
        self.faith_eval = FaithfulnessEvaluator()

    # =====================================
    # Full Evaluation (Single Query)
    # =====================================

    def evaluate_single_query(
        self,
        retrieved_ids: List[str],
        relevant_ids: List[str],
        relevance_grades: Dict[str, float],
        answer: str,
        retrieved_sections: List[Dict],
        k: int = 5
    ) -> Dict:
        """
        Returns comprehensive evaluation metrics.
        """

        precision_k = self.precision_eval.precision_at_k(
            retrieved_ids, relevant_ids, k
        )

        recall_k = self.recall_eval.recall_at_k(
            retrieved_ids, relevant_ids, k
        )

        mrr = self.mrr_eval.reciprocal_rank(
            retrieved_ids, relevant_ids
        )

        ndcg = self.ndcg_eval.ndcg_at_k(
            retrieved_ids, relevance_grades, k
        )

        faithfulness_score = self.faith_eval.lexical_faithfulness(
            answer, retrieved_sections
        )

        hallucination = self.faith_eval.hallucination_flag(
            answer, retrieved_sections
        )

        return {
            "precision_at_k": round(precision_k, 4),
            "recall_at_k": round(recall_k, 4),
            "mrr": round(mrr, 4),
            "ndcg_at_k": round(ndcg, 4),
            "faithfulness_score": round(faithfulness_score, 4),
            "hallucination_flag": hallucination
        }

    # =====================================
    # Multi-Query Evaluation (MRR Focus)
    # =====================================

    def evaluate_multiple_queries(
        self,
        all_retrieved: List[List[str]],
        all_relevant: List[List[str]]
    ) -> Dict:
        """
        Computes metrics across multiple queries.
        """

        mean_mrr = self.mrr_eval.mean_reciprocal_rank(
            all_retrieved,
            all_relevant
        )

        return {
            "mean_mrr": round(mean_mrr, 4)
        }