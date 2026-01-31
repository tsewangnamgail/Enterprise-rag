"""
Document Loader Module
----------------------

This module is responsible for loading raw documents
from different sources (PDF, text, markdown, etc.)
into a normalized internal representation.

This runs OFFLINE during ingestion.
"""

from typing import List, Dict, Any
from pathlib import Path


class DocumentLoader:
    """
    Loads raw documents from disk.
    """

    def __init__(self, data_dir: str):
        """
        Initialize the document loader.

        Args:
            data_dir (str): Path to raw documents directory
        """
        self.data_dir = Path(data_dir)

    def load(self) -> List[Dict[str, Any]]:
        """
        Load all documents from the data directory.

        Returns:
            list: Documents with raw content and basic metadata
        """

        documents = []

        for file_path in self.data_dir.glob("*"):
            if file_path.is_file():
                doc = self._load_file(file_path)
                if doc:
                    documents.append(doc)

        return documents



    # Internal Helpers

    def _load_file(self, file_path: Path) -> Dict[str, Any] | None:
        """
        Load a single file based on its type.
        """

        suffix = file_path.suffix.lower()

        if suffix == ".txt":
            return self._load_text(file_path)
        elif suffix == ".pdf":
            return self._load_pdf(file_path)

        # Future extensions:
        # - Markdown
        # - HTML
        # - DOCX

        return None

    def _load_text(self, file_path: Path) -> Dict[str, Any]:
        """
        Load a plain text file.
        """
        try:
            content = file_path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            # Fallback for other encodings if needed
            content = file_path.read_text(encoding="latin-1")

        return {
            "content": content,
            "metadata": {
                "source": file_path.name,
                "type": "text",
            },
        }

    def _load_pdf(self, file_path: Path) -> Dict[str, Any]:
        """
        Load a PDF file.
        """
        try:
            from pypdf import PdfReader
            reader = PdfReader(file_path)
            content = ""
            for page in reader.pages:
                text = page.extract_text()
                if text:
                    content += text + "\n\n"
            
            return {
                "content": content,
                "metadata": {
                    "source": file_path.name,
                    "type": "pdf",
                },
            }
        except Exception as e:
            print(f"Error loading PDF {file_path}: {e}")
            return None
