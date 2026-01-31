# 🧠 Enterprise RAG System

A high-performance, modular Retrieval-Augmented Generation (RAG) system built for enterprise use cases. This project leverages **Groq** for ultra-fast inference and **ChromaDB** for local vector storage, wrapped in a clean **Streamlit** interface.

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![LangChain](https://img.shields.io/badge/LangChain-v0.2-green)
![Groq](https://img.shields.io/badge/LLM-Groq-orange)
![ChromaDB](https://img.shields.io/badge/Vector%20DB-Chroma-purple)

## ✨ Key Features

- **🚀 Ultra-Fast Generations**: Powered by Groq's LPU inference engine (Llama 3, Gemma 2, Mixtral).
- **💾 Local Vector Storage**: Uses ChromaDB for privacy-first, persisting embedding storage.
- **🔍 Hybrid Retrieval**: Modular architecture designed to support both Vector Search and BM25 (Keyword) search.
- **📄 Multi-Format Ingestion**: Supports PDF and Text file ingestion out of the box.
- **🛠️ Configurable UI**: Dynamic sidebar controls for model selection, temperature, and retrieval Top-K.
- **🐞 Debug Mode**: Inspect raw source documents, relevance scores, and pipeline traces.

## 🏗️ Architecture

The system is split into two main pipelines:

1.  **Ingestion Pipeline (Offline)**
    *   Loads documents from `data/raw/`
    *   Chunks text with overlap (splitting strategy)
    *   Generates Embeddings (FastEmbed)
    *   Stores vectors in `chroma_db/`

2.  **Retrieval Pipeline (Online)**
    *   **Rewrite**: Optimizes user queries for search.
    *   **Retrieve**: Fetches relevant chunks from ChromaDB.
    *   **Rerank**: Sorts results by relevance score.
    *   **Generate**: Synthesizes the final answer using Groq LLM.

## 🚀 Getting Started

### Prerequisites

*   Python 3.11+
*   [uv](https://github.com/astral-sh/uv) (Recommended) or pip
*   A valid [Groq API Key](https://console.groq.com/)

### 1. Installation

Clone the repository and install dependencies:

```bash
# Using uv (Recommended)
uv sync

# OR using pip
pip install -r requirements.txt
```

### 2. Configuration

Create a `.env` file in the root directory:

```bash
GROQ_API_KEY=gsk_your_groq_api_key_here
```

### 3. Data Ingestion

Place your documents (`.pdf`, `.txt`) in the `data/raw/` folder. Then run the ingestion script:

```bash
uv run ingest.py
```

This will create a persistent vector database in the `chroma_db/` folder.

### 4. Run the Application

Launch the Streamlit interface:

```bash
uv run streamlit run frontend/app.py
```

## 📂 Project Structure

```
├── backend/
│   ├── ingestion/       # Loader, Chunker, Metadata logic
│   ├── retrieval/       # Search, Reranking, Filtering
│   ├── llm/             # LLM Interface (Groq)
│   └── pipeline.py      # Main RAG orchestrator
├── frontend/
│   ├── components/      # UI widgets (Chat, Sidebar)
│   ├── state/           # Session state management
│   └── app.py           # Main Streamlit entrypoint
├── config/              # Configuration files
├── data/                # Raw documents and indexes
├── ingest.py            # Data processing script
└── .env                 # Secrets (Not committed)
```

## 🤝 Contributing

Contributions are welcome! Please run the ingestion script locally to verify changes before submitting a PR.
