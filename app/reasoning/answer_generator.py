# app/reasoning/answer_generator.py

import json
from datetime import datetime
from app.core.exceptions import RetrievalException


class AnswerGenerator:
    """
    Generates final grounded answer using LLM.
    """

    def __init__(self, llm_client):
        self.llm = llm_client

    async def generate(
        self,
        query: str,
        aggregated_context: str
    ) -> dict:
        """
        Returns:
        {
            "answer": "...",
            "confidence_score": float
        }
        """

        if not aggregated_context.strip():
            return {
                "answer": "No relevant information found in the document.",
                "confidence_score": 0.0
            }

        prompt = self._build_prompt(query, aggregated_context)

        try:
            response_text = await self.llm.generate(prompt)
            parsed = json.loads(response_text)

            return {
                "answer": parsed.get("answer", ""),
                "confidence_score": parsed.get("confidence_score", 0.5)
            }

        except Exception as e:
            raise RetrievalException(
                details=f"Answer generation failed: {str(e)}"
            )

    # =====================================
    # Prompt Builder
    # =====================================

    def _build_prompt(self, query: str, context: str) -> str:
        return f"""
You are a grounded document question answering assistant.

Use ONLY the provided context to answer the question.
If the answer is not in the context, say:
"Information not available in the document."

User Question:
{query}

Context:
{context}

Instructions:
- Answer concisely.
- Do NOT hallucinate.
- Base answer strictly on context.
- Return ONLY valid JSON:
{{
  "answer": "your answer here",
  "confidence_score": 0.0 to 1.0
}}

Respond ONLY with valid JSON.
""".strip()