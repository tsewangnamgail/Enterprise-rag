"""
Query Rewriting Module
----------------------

This module is responsible for improving user queries before retrieval.
It handles vague queries, expands intent, and normalizes language
to improve retrieval recall.
"""

from typing import Dict, Any
from groq import Groq


class QueryRewriter:
    """
    Rewrites and enriches user queries to improve retrieval quality.
    """

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize the query rewriter.

        Args:
            config (dict): Configuration for rewrite behavior and models
        """
        self.config = config
        self.client = Groq(api_key=config.get("GROQ_API_KEY"))

        self.model = config.get("REWRITE_MODEL", "llama-3.1-8b-instant")

    def rewrite(self, query: str) -> str:
        """
        Rewrite a user query into a more retrieval-friendly form.

        Args:
            query (str): Original user query

        Returns:
            str: Rewritten query
        """

        prompt = (
            "Rewrite the following user query to make it clearer, more specific, "
            "and optimized for document retrieval. Do NOT answer the question.\n\n"
            f"User query: {query}\n\n"
            "Rewritten query:"
        )

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.2,
            )

            rewritten_query = response.choices[0].message.content.strip()
            return rewritten_query

        except Exception:
            # Fallback to original query if LLM fails
            return query.strip()
