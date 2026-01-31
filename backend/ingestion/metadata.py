"""
Metadata Enrichment Module
--------------------------

This module enriches document chunks with additional metadata
required for enterprise-grade filtering, ranking, and auditing.

Runs OFFLINE during ingestion.
"""

from typing import List, Dict, Any
from datetime import datetime


class MetadataEnricher:
    """
    Adds and normalizes metadata for document chunks.
    """

    def __init__(self, default_metadata: Dict[str, Any] | None = None):
        """
        Initialize the metadata enricher.

        Args:
            default_metadata (dict): Metadata applied to all documents
        """
        self.default_metadata = default_metadata or {}

    def enrich(
        self,
        chunks: List[Dict[str, Any]],
    ) -> List[Dict[str, Any]]:
        """
        Enrich document chunks with metadata.

        Args:
            chunks (list): Chunked documents

        Returns:
            list: Enriched document chunks
        """

        enriched_chunks = []

        for chunk in chunks:
            metadata = chunk.get("metadata", {}).copy()

            # Add default metadata
            metadata.update(self.default_metadata)

            # Add ingestion timestamp
            metadata["ingested_at"] = datetime.utcnow().isoformat()

            enriched_chunks.append(
                {
                    "id": chunk["id"],
                    "content": chunk["content"],
                    "metadata": metadata,
                }
            )

        return enriched_chunks
