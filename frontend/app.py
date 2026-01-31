import streamlit as st
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Add project root to sys.path
root_dir = str(Path(__file__).resolve().parent.parent)
if root_dir not in sys.path:
    sys.path.append(root_dir)

from backend.pipeline import RAGPipeline
from frontend.state.session import init_session_state
from frontend.components.sidebar import render_sidebar
from frontend.components.chat_ui import (
    render_chat_history, 
    render_user_message, 
    render_assistant_response
)
from frontend.components.result_view import render_sources, render_debug_info

load_dotenv()

# 1. App Setup
st.set_page_config(page_title="Enterprise RAG", layout="wide")
st.title("🧠 Enterprise-Grade RAG System")

# 2. State Initialization
init_session_state()

# 3. Sidebar Configuration
render_sidebar()

# 4. Pipeline Initialization
# We use st.cache_resource so we don't reload models on every interaction
@st.cache_resource
def get_pipeline():
    # Base config from env
    base_config = {
        "GROQ_API_KEY": os.getenv("GROQ_API_KEY"),
        "model": "gemma2-9b-it"
    }
    return RAGPipeline(config=base_config)

pipeline = get_pipeline()

# Update pipeline config from session state (dynamic settings)
pipeline.config.update(st.session_state.rag_config)


# 5. Chat Interface
render_chat_history()

if query := st.chat_input("Ask a question about your documents..."):
    
    # Render user message immediately
    render_user_message(query)

    # Execute Pipeline
    with st.spinner("Thinking..."):
        try:
            result = pipeline.run(
                query=query,
                filters=None,
                debug=st.session_state.debug_mode,
            )
            
            answer = result["answer"]
            sources = result.get("sources", [])
            debug_info = result.get("debug", {})

            # Render Assistant Response
            render_assistant_response(answer)
            
            # Show Sources & Debug (outside chat bubble for better visibility)
            render_sources(sources)
            if st.session_state.debug_mode:
                render_debug_info(debug_info)

        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
