import streamlit as st
from typing import List, Dict, Any

def render_sources(sources: List[Dict[str, Any]]):
    """
    Render the list of source documents used for the answer.
    """
    if not sources:
        return

    with st.expander("📚 Source Documents", expanded=False):
        for idx, source in enumerate(sources):
            score = source.get("score", 0.0)
            meta = source.get("metadata", {})
            source_name = meta.get("source", "Unknown Source")
            
            st.markdown(f"**{idx+1}. {source_name}** (Relevance: {score:.4f})")
            st.text(source.get("content", "")[:300] + "...")
            st.divider()

def render_debug_info(debug_data: Dict[str, Any]):
    """
    Render debug information if enabled.
    """
    if not debug_data:
        return

    with st.expander("🐞 Debug Trace", expanded=False):
        st.json(debug_data)
