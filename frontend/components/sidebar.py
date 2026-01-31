import streamlit as st

def render_sidebar():
    """
    Render the configuration sidebar.
    """
    with st.sidebar:
        st.header("⚙️ Configuration")

        st.markdown("### Retrieval Settings")
        
        top_k = st.slider(
            "Retrieval Top-K",
            min_value=1,
            max_value=20,
            value=st.session_state.rag_config["top_k"],
            help="Number of chunks to retrieve from the vector database."
        )
        st.session_state.rag_config["top_k"] = top_k

        # Placeholder for future hybrid toggle
        # hybrid = st.toggle("Enable Hybrid Search (BM25 + Vector)", value=True)
        # st.session_state.rag_config["enable_hybrid"] = hybrid

        st.markdown("---")
        st.markdown("### LLM Settings")

        model = st.selectbox(
            "Model",
            options=["gemma2-9b-it", "llama-3.1-8b-instant", "llama3-70b-8192"],
            index=0
        )
        st.session_state.rag_config["model"] = model

        temp = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=1.0,
            value=st.session_state.rag_config["temperature"],
            step=0.1
        )
        st.session_state.rag_config["temperature"] = temp

        st.markdown("---")
        
        st.session_state.debug_mode = st.checkbox(
            "Show Debug Info",
            value=st.session_state.debug_mode
        )

        st.markdown("---")
        st.caption("Enterprise RAG v0.1")
