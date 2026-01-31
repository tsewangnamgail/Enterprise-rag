"""
Enterprise-Grade RAG Pipeline
----------------------------

This module orchestrates the full Retrieval-Augmented Generation (RAG) flow.
It does NOT implement business logic itself.
It only coordinates the order of execution.
"""

from typing import Dict, Any

# Import real components
from backend.retrieval.rewrite import QueryRewriter
from backend.retrieval.hybrid import HybridRetriever
from backend.retrieval.reranker import Reranker
from backend.retrieval.filters import MetadataFilter
from backend.context.compressor import ContextCompressor
from backend.llm.generator import AnswerGenerator


class RAGPipeline:
    """
    Orchestrates the end-to-end RAG workflow:
    Query rewrite -> Retrieval -> Reranking -> Filtering
    -> Context compression -> Answer generation
    """

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize pipeline with configuration.

        Args:
            config (dict): Global configuration (models, top-k, flags)
        """
        self.config = config

        # Instantiate pipeline components
        self.rewriter = QueryRewriter(config)
        self.retriever = HybridRetriever(config)
        self.reranker = Reranker(config)
        self.filter = MetadataFilter(config)
        self.compressor = ContextCompressor(config)
        self.generator = AnswerGenerator(config)

    def run(
        self,
        query: str,
        filters: Dict[str, Any] | None = None,
        debug: bool = False,
    ) -> Dict[str, Any]:
        """
        Execute the full RAG pipeline.

        Args:
            query (str): User input question
            filters (dict): Metadata filters (date, source, version, etc.)
            debug (bool): Whether to return debug information

        Returns:
            dict: Final answer, sources, and optional debug data
        """

        # 1️⃣ Query Rewriting
        rewritten_query = self.rewriter.rewrite(query)

        # 2️⃣ High-recall Retrieval
        candidates = self.retriever.retrieve(rewritten_query)

        # 3️⃣ Reranking
        ranked_chunks = self.reranker.rerank(
            rewritten_query, candidates
        )

        # 4️⃣ Metadata Filtering
        filtered_chunks = self.filter.apply(
            ranked_chunks, filters
        )

        # 5️⃣ Context Compression
        compressed_context = self.compressor.compress(
            rewritten_query, filtered_chunks
        )

        # 6️⃣ Final Answer Generation
        answer = self.generator.generate(
            rewritten_query, compressed_context
        )

        response = {
            "answer": answer,
            "sources": filtered_chunks,
        }

        if debug:
            response["debug"] = {
                "original_query": query,
                "rewritten_query": rewritten_query,
                "num_candidates": len(candidates),
                "num_after_rerank": len(ranked_chunks),
                "num_after_filter": len(filtered_chunks),
            }

        return response
