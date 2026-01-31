"""
Document Chunking Module
------------------------

This module splits documents into smaller chunks that can be
indexed and retrieved effectively.

Chunking strategy has a HUGE impact on RAG quality.
"""

from typing import List, Dict, Any


class DocumentChunker:
    """
    Splits documents into smaller, retrievable chunks.
    """

    def __init__(
        self,
        chunk_size: int = 500,
        chunk_overlap: int = 50,
    ):
        """
        Initialize the chunker.

        Args:
            chunk_size (int): Number of characters per chunk
            chunk_overlap (int): Overlap between chunks
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def chunk(self, documents: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Chunk a list of documents.

        Args:
            documents (list): Loaded documents

        Returns:
            list: Chunked documents
        """

        chunks = []

        for doc in documents:
            content = doc.get("content", "")
            metadata = doc.get("metadata", {})

            if not content:
                continue

            doc_chunks = self._split_text(content)

            for idx, text_chunk in enumerate(doc_chunks):
                chunks.append(
                    {
                        "id": f"{metadata.get('source', 'doc')}_{idx}",
                        "content": text_chunk,
                        "metadata": metadata,
                    }
                )

        return chunks



    # Internal Helpers

    def _split_text(self, text: str) -> List[str]:
        """
        Split text into overlapping chunks.
        """

        chunks = []
        start = 0
        text_length = len(text)

        while start < text_length:
            end = start + self.chunk_size
            chunk = text[start:end]
            chunks.append(chunk)

            start = end - self.chunk_overlap
            if start < 0:
                start = 0

        return chunks
