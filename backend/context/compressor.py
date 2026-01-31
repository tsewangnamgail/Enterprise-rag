"""
Context Compression Module
--------------------------

This module reduces noise and token usage by compressing
retrieved document chunks into a compact, high-signal context
for the LLM.

The goal is NOT summarization for humans,
but optimization for LLM consumption.
"""

from typing import List, Dict, Any


class ContextCompressor:
    """
    Compresses and refines retrieved document chunks
    into a concise context for answer generation.
    """

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize the context compressor.

        Args:
            config (dict): Compression configuration
        """
        self.config = config

    def compress(
        self,
        query: str,
        chunks: List[Dict[str, Any]],
    ) -> str:
        """
        Compress document chunks into a single context string.

        Args:
            query (str): Rewritten user query
            chunks (list): Filtered, reranked document chunks

        Returns:
            str: Compressed context
        """

        if not chunks:
            return ""

        # Placeholder compression logic
        # Later this may include:
        # - Sentence-level extraction
        # - Redundancy removal
        # - Query-aware summarization
        # - Token-length constraints

        context_parts = []

        for chunk in chunks:
            content = chunk.get("content", "")
            if content:
                context_parts.append(content)

        # Simple join for now (will be optimized later)
        compressed_context = "\n\n".join(context_parts)

        return compressed_context
