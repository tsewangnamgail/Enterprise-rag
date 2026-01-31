import os
import sys
from pathlib import Path

# Add project root to sys.path
sys.path.append(str(Path(__file__).parent))

from backend.ingestion.loader import DocumentLoader
from backend.ingestion.chunker import DocumentChunker
from backend.ingestion.metadata import MetadataEnricher
from langchain_community.embeddings.fastembed import FastEmbedEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

def ingest():
    print("🚀 Starting Ingestion...")
    
    # Define paths
    base_dir = Path(__file__).parent
    raw_dir = base_dir / "data" / "raw"
    chroma_dir = base_dir / "chroma_db"
    
    if not raw_dir.exists():
        print(f"❌ Data directory not found: {raw_dir}")
        return

    # 1. Load
    loader = DocumentLoader(str(raw_dir))
    docs = loader.load()
    print(f"✅ Loaded {len(docs)} documents.")

    if not docs:
        print("⚠️ No documents found. Add .txt files to data/raw/")
        return

    # 2. Chunk
    chunker = DocumentChunker()
    chunks = chunker.chunk(docs)
    print(f"✅ Created {len(chunks)} chunks.")

    # 3. Enrich
    enricher = MetadataEnricher()
    enriched_chunks = enricher.enrich(chunks)
    print("✅ Metadata enriched.")

    # 4. Store in Chroma
    # Convert dicts back to LangChain Documents for Chroma
    langchain_docs = []
    for chunk in enriched_chunks:
        # Ensure metadata values are strings, ints, floats, or bools for Chroma
        clean_metadata = {}
        for k, v in chunk["metadata"].items():
            if isinstance(v, (str, int, float, bool)):
                clean_metadata[k] = v
            else:
                clean_metadata[k] = str(v)
        
        # Add id to metadata for retrieval
        clean_metadata["id"] = chunk["id"]

        langchain_docs.append(Document(
            page_content=chunk["content"],
            metadata=clean_metadata
        ))

    if langchain_docs:
        embeddings = FastEmbedEmbeddings()
        vector_store = Chroma(
            persist_directory=str(chroma_dir),
            embedding_function=embeddings,
            collection_name="enterprise_rag"
        )
        # Add to vector store
        vector_store.add_documents(langchain_docs)
        print(f"✅ Stored {len(langchain_docs)} chunks in ChromaDB at {chroma_dir}.")
    else:
        print("⚠️ No documents to store.")

if __name__ == "__main__":
    ingest()
