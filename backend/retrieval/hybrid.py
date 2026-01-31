"""
Hybrid Retrieval Module
----------------------

This module implements high-recall retrieval by combining:
- Keyword-based search (BM25)
- Semantic vector search (embeddings)

The goal here is RECALL, not precision.
"""

from typing import List, Dict, Any


class HybridRetriever:
    """
    Performs hybrid retrieval using BM25 and vector similarity search.
    """

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize the hybrid retriever.

        Args:
            config (dict): Retrieval configuration (top-k values, weights, etc.)
        """
        self.config = config

        # Initialize Embeddings and Vector Store
        try:
            from langchain_community.embeddings.fastembed import FastEmbedEmbeddings
            from langchain_chroma import Chroma
            
            self.embeddings = FastEmbedEmbeddings()
            self.vector_store = Chroma(
                persist_directory="./chroma_db",
                embedding_function=self.embeddings,
                collection_name="enterprise_rag"
            )
        except Exception as e:
            print(f"Error initializing vector store: {e}")
            self.vector_store = None

        self.bm25_index = None # Placeholder for now

    def retrieve(self, query: str) -> List[Dict[str, Any]]:
        """
        Retrieve high-recall candidate chunks using hybrid search.

        Args:
            query (str): Rewritten query

        Returns:
            List[dict]: Candidate chunks with basic metadata
        """
        # 1️ Keyword-based retrieval (BM25) - Skipping for now or implementing if index exists
        bm25_results = self._bm25_search(query)

        # 2️ Semantic retrieval (Vector search)
        vector_results = self._vector_search(query)

        # 3️ Merge & deduplicate results
        candidates = self._merge_results(
            bm25_results, vector_results
        )

        return candidates

    # Internal Search Methods

    def _bm25_search(self, query: str) -> List[Dict[str, Any]]:
        """
        Perform keyword-based BM25 search.
        """
        # Currently a placeholder. 
        # To implement: need to load corpus and build BM25 index.
        return []

    def _vector_search(self, query: str) -> List[Dict[str, Any]]:
        """
        Perform semantic vector similarity search.
        """
        if not self.vector_store:
            return []
        
        k = self.config.get("top_k", 5)
        
        try:
            # similarity_search_with_score returns (doc, score)
            results = self.vector_store.similarity_search_with_score(query, k=k)
            
            formatted_results = []
            for doc, score in results:
                formatted_results.append({
                    "id": doc.metadata.get("id", "unknown"), # Ensure ID is preserved
                    "content": doc.page_content,
                    "metadata": doc.metadata,
                    "score": score
                })
            return formatted_results
        except Exception as e:
            print(f"Error in vector search: {e}")
            return []

    def _merge_results(
        self,
        bm25_results: List[Dict[str, Any]],
        vector_results: List[Dict[str, Any]],
    ) -> List[Dict[str, Any]]:
        """
        Merge and deduplicate BM25 and vector results.

        Deduplication should be based on document/chunk IDs.
        """

        merged = {}
        for result in bm25_results + vector_results:
            chunk_id = result.get("id")
            if chunk_id not in merged:
                merged[chunk_id] = result

        return list(merged.values())
