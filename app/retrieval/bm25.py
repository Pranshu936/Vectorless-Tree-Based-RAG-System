# app/retrieval/bm25.py

import math
import re
from collections import Counter
from typing import List, Tuple


class BM25:
    """
    Simple BM25 implementation for ranking documents or text blocks.
    """

    def __init__(self, documents: List[str], k: float = 1.5, b: float = 0.75):
        self.documents = documents
        self.k = k
        self.b = b

        self.tokenized_docs = [self._tokenize(doc) for doc in documents]
        self.doc_freqs = []
        self.idf = {}
        self.doc_len = []
        self.avg_doc_len = 0

        self._initialize()

    # =====================================
    # Initialization
    # =====================================

    def _initialize(self):
        num_docs = len(self.tokenized_docs)
        df = Counter()
        total_len = 0

        for tokens in self.tokenized_docs:
            frequencies = Counter(tokens)
            self.doc_freqs.append(frequencies)
            total_len += len(tokens)
            for token in frequencies.keys():
                df[token] += 1

        self.doc_len = [len(doc) for doc in self.tokenized_docs]
        self.avg_doc_len = total_len / num_docs if num_docs > 0 else 0

        # Compute IDF
        for term, freq in df.items():
            self.idf[term] = math.log(
                1 + (num_docs - freq + 0.5) / (freq + 0.5)
            )

    # =====================================
    # Tokenization
    # =====================================

    def _tokenize(self, text: str) -> List[str]:
        return re.findall(r"\b\w+\b", text.lower())

    # =====================================
    # Scoring
    # =====================================

    def score(self, query: str) -> List[Tuple[int, float]]:
        """
        Returns list of (doc_index, score)
        """
        query_tokens = self._tokenize(query)
        scores = []

        for idx, doc_tokens in enumerate(self.tokenized_docs):
            score = 0.0
            frequencies = self.doc_freqs[idx]
            doc_length = self.doc_len[idx]

            for token in query_tokens:
                if token not in frequencies:
                    continue

                tf = frequencies[token]
                idf = self.idf.get(token, 0)

                numerator = tf * (self.k + 1)
                denominator = tf + self.k * (
                    1 - self.b + self.b * (doc_length / self.avg_doc_len)
                )

                score += idf * (numerator / denominator)

            scores.append((idx, score))

        return sorted(scores, key=lambda x: x[1], reverse=True)

    # =====================================
    # Top-K Retrieval
    # =====================================

    def top_k(self, query: str, k: int = 5) -> List[Tuple[int, float]]:
        scored = self.score(query)
        return scored[:k]