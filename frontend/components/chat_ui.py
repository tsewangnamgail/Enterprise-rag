import streamlit as st

def render_chat_history():
    """
    Render previous messages in the chat history.
    """
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

def render_user_message(content: str):
    """
    Render a new user message.
    """
    with st.chat_message("user"):
        st.markdown(content)
    
    st.session_state.messages.append({"role": "user", "content": content})

def render_assistant_response(content: str):
    """
    Render the assistant's response.
    """
    with st.chat_message("assistant"):
        st.markdown(content)
    
    st.session_state.messages.append({"role": "assistant", "content": content})
