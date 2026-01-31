"""
Answer Generation Module
------------------------

This module is responsible for generating the final answer
using an LLM, based strictly on the provided context.

The LLM must NOT invent information outside the context.
"""

from typing import Dict, Any


class AnswerGenerator:
    """
    Generates final answers using a Large Language Model.
    """

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize the answer generator.

        Args:
            config (dict): LLM configuration (model name, temperature, etc.)
        """
        self.config = config
        self.llm_client = None  # Placeholder for LLM client

    def generate(
        self,
        query: str,
        context: str,
    ) -> str:
        """
        Generate a final answer using the provided context.

        Args:
            query (str): Rewritten user query
            context (str): Compressed retrieval context

        Returns:
            str: Final generated answer
        """

        if not context:
            return "I don't have enough information in the provided context to answer this question."

        try:
            from langchain_groq import ChatGroq
            from langchain_core.prompts import ChatPromptTemplate
            import os
            from dotenv import load_dotenv

            load_dotenv()

            api_key = os.getenv("GROQ_API_KEY")
            if not api_key:
                return "Error: GROQ_API_KEY not found in environment variables."

            llm = ChatGroq(
                temperature=self.config.get("temperature", 0.0),
                model_name=self.config.get("model", "llama3-70b-8192"), # Default to a good model
                groq_api_key=api_key
            )

            prompt_template = ChatPromptTemplate.from_messages([
                ("system", "You are an expert assistant. Answer the question specifically using the context provided below. If the answer is not in the context, say so. Do not invent facts."),
                ("user", "Context: {context}\n\nQuestion: {query}")
            ])

            chain = prompt_template | llm

            response = chain.invoke({"context": context, "query": query})
            return response.content

        except Exception as e:
            return f"Error generating answer: {str(e)}"
