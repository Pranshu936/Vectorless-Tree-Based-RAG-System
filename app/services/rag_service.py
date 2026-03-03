
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime
from typing import Optional

from app.config import settings
from app.security.access_control import AccessControl
from app.reasoning.query_analyzer import QueryAnalyzer
from app.reasoning.query_rewriter import QueryRewriter
from app.tree_index.tree_serializer import TreeSerializer
from app.tree_index.tree_navigator import TreeNavigator
from app.tree_index.tree_builder import TreeBuilder
from app.tree_index.tree_utils import TreeUtils
from app.retrieval.postgres_search import PostgresSearch
from app.retrieval.rank_fusion import RankFusion
from app.retrieval.reranker import LLMReRanker
from app.reasoning.evidence_aggregator import EvidenceAggregator
from app.reasoning.answer_generator import AnswerGenerator
from app.reasoning.confidence import ConfidenceCalculator
from app.models.query_log import QueryLog


# Placeholder LLM client (replace with real one)
class DummyLLM:
    async def generate(self, prompt: str) -> str:
        return '{"answer": "Sample response", "confidence_score": 0.5}'


class RAGService:

    def __init__(self):
        self.access_control = AccessControl()
        self.query_analyzer = QueryAnalyzer()
        self.llm = DummyLLM()  # Replace with real LLM client
        self.query_rewriter = QueryRewriter(self.llm)
        self.tree_serializer = TreeSerializer()
        self.tree_utils = TreeUtils()
        self.postgres_search = PostgresSearch()
        self.rank_fusion = RankFusion()
        self.reranker = LLMReRanker(self.llm)
        self.aggregator = EvidenceAggregator()
        self.answer_generator = AnswerGenerator(self.llm)
        self.confidence_calc = ConfidenceCalculator()

    async def run(
        self,
        db: AsyncSession,
        tenant_id,
        query: str,
        options: Optional[object] = None
    ):

       
        await self.access_control.validate_tenant_exists(db, tenant_id)

       
        analysis = self.query_analyzer.analyze(query)

        
        queries = await self.query_rewriter.rewrite(query)

        
        from app.models.tree_node import TreeNode
        from app.models.document import Document
        from sqlalchemy import select

        result = await db.execute(
            select(TreeNode)
            .join(Document, TreeNode.document_id == Document.id)
            .where(Document.tenant_id == tenant_id)
            .order_by(TreeNode.order_index)
        )

        nodes = result.scalars().all()


        nested_tree = self.tree_serializer.build_nested_tree(nodes)

        
        selected_node_ids = None
        if analysis["is_complex"]:
            navigator = TreeNavigator(self.llm)
            selection = await navigator.select_relevant_nodes(
                query=query,
                tree=nested_tree
            )
            selected_node_ids = selection.selected_node_ids

        
        ranked_lists = []
        for q in queries:
            results = await self.postgres_search.search(
                db=db,
                tenant_id=tenant_id,
                query=q,
                node_ids=selected_node_ids,
                top_k=options.top_k if options and options.top_k else settings.TOP_K
            )
            ranked_lists.append(results)

        
        if settings.ENABLE_RAG_FUSION and len(ranked_lists) > 1:
            fused = self.rank_fusion.fuse(ranked_lists)
            candidates = fused
        else:
            candidates = ranked_lists[0] if ranked_lists else []

        
        reranked = await self.reranker.rerank(
            query=query,
            candidates=candidates,
            top_k=settings.TOP_K
        )

        
        deduped = self.aggregator.deduplicate(reranked)
        context = self.aggregator.aggregate(deduped)

        
        answer_result = await self.answer_generator.generate(
            query=query,
            aggregated_context=context
        )

        
        final_confidence = self.confidence_calc.compute(
            retrieved_sections=deduped,
            llm_confidence=answer_result["confidence_score"],
            is_complex_query=analysis["is_complex"]
        )

        
        query_log = QueryLog(
            tenant_id=tenant_id,
            query_text=query,
            retrieved_node_ids=str([str(r["id"]) for r in deduped]),
            answer=answer_result["answer"],
            confidence_score=final_confidence,
            latency_ms=None
        )

        db.add(query_log)
        await db.commit()

        
        retrieved_nodes = [
            {
                "node_id": r["id"],
                "title": r["title"],
                "level": 1,
                "relevance_score": r.get("rank", r.get("fusion_score", 0))
            }
            for r in deduped
        ]

        return {
            "answer": answer_result["answer"],
            "confidence_score": final_confidence,
            "retrieved_nodes": retrieved_nodes
        }