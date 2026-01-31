import streamlit as st
from typing import Dict, Any

def init_session_state():
    """
    Initialize the Streamlit session state for the RAG application.
    """
    
    # Chat History
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Pipeline Configuration
    if "rag_config" not in st.session_state:
        st.session_state.rag_config = {
            "top_k": 5,
            "rerank_top_k": 3,
            "model": "gemma2-9b-it",
            "temperature": 0.0,
            "enable_hybrid": True
        }

    # Debug / Dev flags
    if "debug_mode" not in st.session_state:
        st.session_state.debug_mode = False
