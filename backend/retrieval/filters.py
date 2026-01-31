"""
Metadata Filtering Module
-------------------------

This module applies business rules and metadata-based constraints
to retrieved and reranked document chunks.

Filtering is deterministic and MUST NOT rely on LLM reasoning.
"""

from typing import List, Dict, Any, Optional


class MetadataFilter:
    """
    Filters document chunks based on metadata constraints.
    """

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize metadata filter.

        Args:
            config (dict): Filtering configuration
        """
        self.config = config

    def apply(
        self,
        chunks: List[Dict[str, Any]],
        filters: Optional[Dict[str, Any]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Apply metadata filters to reranked chunks.

        Args:
            chunks (list): Reranked document chunks
            filters (dict): Runtime filters (date, source, version, etc.)

        Returns:
            list: Filtered chunks
        """

        if not chunks or not filters:
            return chunks

        filtered_chunks = []

        for chunk in chunks:
            if self._passes_filters(chunk, filters):
                filtered_chunks.append(chunk)

        return filtered_chunks


    # Internal Helpers

    def _passes_filters(
        self,
        chunk: Dict[str, Any],
        filters: Dict[str, Any],
    ) -> bool:
        """
        Check whether a chunk satisfies all filter conditions.
        """

        metadata = chunk.get("metadata", {})

        # Example filter checks (placeholders)
        for key, expected_value in filters.items():
            actual_value = metadata.get(key)

            if actual_value is None:
                return False

            if actual_value != expected_value:
                return False

        return True
