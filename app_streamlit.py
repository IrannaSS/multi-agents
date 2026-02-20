"""
Streamlit Web UI for Multi-Agent RAG System
Simple chat interface with conversation history
"""
import streamlit as st
from datetime import datetime
from coordinator import Coordinator
from llm_client import llm
from logger import logger
import sys

# Page config
st.set_page_config(
    page_title="Multi-Agent RAG System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better chat display
st.markdown("""
<style>
    .main {
        background-color: #0e1117;
    }
    .stTextInput > div > div > input {
        background-color: #262730;
    }
    .chat-message {
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        display: flex;
        flex-direction: column;
    }
    .user-message {
        background-color: #2b313e;
        border-left: 4px solid #4CAF50;
    }
    .assistant-message {
        background-color: #1e222a;
        border-left: 4px solid #2196F3;
    }
    .cached-message {
        background-color: #1e222a;
        border-left: 4px solid #FFC107;
    }
    .message-header {
        font-weight: bold;
        margin-bottom: 0.5rem;
        font-size: 0.9rem;
    }
    .time-badge {
        font-size: 0.75rem;
        color: #888;
        margin-top: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def initialize_system():
    """Initialize the coordinator (cached to avoid reinitializing)"""
    try:
        # Check Ollama connection
        if not llm.check_connection():
            st.error("❌ Cannot connect to Ollama. Please ensure Ollama is running.")
            st.info("Run: ollama serve")
            st.stop()
        
        coordinator = Coordinator()
        logger.info("Streamlit UI initialized successfully")
        return coordinator
    except Exception as e:
        st.error(f"❌ Failed to initialize system: {e}")
        logger.error(f"Initialization error: {e}")
        st.stop()


def display_message(role, content, metadata=None):
    """Display a chat message with formatting"""
    if role == "user":
        css_class = "user-message"
        icon = "👤"
        header = "You"
    elif metadata and metadata.get("source") == "cache":
        css_class = "cached-message"
        icon = "⚡"
        header = "Assistant (Cached)"
    else:
        css_class = "assistant-message"
        icon = "🤖"
        header = "Assistant"
    
    st.markdown(f"""
    <div class="chat-message {css_class}">
        <div class="message-header">{icon} {header}</div>
        <div class="message-content">{content}</div>
        {f'<div class="time-badge">⏱️ {metadata.get("time", "")}</div>' if metadata and metadata.get("time") else ''}
    </div>
    """, unsafe_allow_html=True)


def main():
    # Title
    st.title("🤖 Multi-Agent RAG System")
    st.caption("5-Agent Architecture with Vector DB & MCP Protocol")
    
    # Initialize system
    coordinator = initialize_system()
    
    # Initialize session state
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Sidebar
    with st.sidebar:
        st.header("📊 System Info")
        
        # Get stats
        stats = coordinator.get_stats()
        
        st.metric("Total Conversations", stats.get("total_conversations", 0))
        st.metric("Embedding Model", stats.get("embedding_model", "N/A")[:20])
        
        st.divider()
        
        # Settings
        st.header("⚙️ Settings")
        
        show_metadata = st.checkbox("Show metadata", value=True)
        auto_scroll = st.checkbox("Auto-scroll", value=True)
        
        st.divider()
        
        # Clear history
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
        
        # Clear database
        st.divider()
        st.header("⚠️ Danger Zone")
        if st.button("🔥 Clear Vector DB", use_container_width=True, type="secondary"):
            if st.session_state.get("confirm_clear"):
                coordinator.vector_db.clear_database()
                st.success("Database cleared!")
                st.session_state.confirm_clear = False
                st.rerun()
            else:
                st.session_state.confirm_clear = True
                st.warning("Click again to confirm")
        
        st.divider()
        
        # Help
        with st.expander("💡 Help"):
            st.markdown("""
            **How to use:**
            - Type your question or request
            - System automatically routes to WEB or CODE pipeline
            - Cached responses are instant (⚡)
            
            **Examples:**
            - "Who is the PM of India?" (WEB)
            - "Write a calculator class" (CODE)
            - "Latest AI news" (WEB)
            """)
    
    # Main chat area
    st.header("💬 Chat")
    
    # Display chat history
    chat_container = st.container()
    with chat_container:
        for message in st.session_state.messages:
            if message["role"] == "user":
                display_message("user", message["content"])
            else:
                display_message("assistant", message["content"], message.get("metadata"))
    
    # Input area
    st.divider()
    
    # Query input
    query = st.chat_input("Ask me anything...", key="chat_input")
    
    if query:
        # Add user message to history
        st.session_state.messages.append({
            "role": "user",
            "content": query
        })
        
        # Display user message immediately
        with chat_container:
            display_message("user", query)
        
        # Process query
        with st.spinner("🤖 Processing..."):
            start_time = datetime.now()
            
            try:
                result = coordinator.process_query(query)
                
                end_time = datetime.now()
                duration = (end_time - start_time).total_seconds()
                
                if result["status"] == "success":
                    # Get answer
                    answer = result.get("code") or result.get("answer", "No response generated")
                    
                    # Format answer with pipeline info
                    pipeline = result.get("pipeline", "UNKNOWN")
                    source = result.get("source", "new")
                    
                    if source == "cache":
                        similarity = result.get("similarity", 0)
                        formatted_answer = f"✨ **CACHED RESPONSE** (Similarity: {similarity:.1%})\n\n{answer}"
                    else:
                        formatted_answer = f"**{pipeline} Pipeline**\n\n{answer}"
                    
                    # Add metadata
                    metadata = {
                        "pipeline": pipeline,
                        "source": source,
                        "time": f"{duration:.1f}s"
                    }
                    
                    if show_metadata and source != "cache":
                        if "sources" in result and result["sources"]:
                            formatted_answer += f"\n\n**Sources:** {len(result['sources'])} URLs"
                    
                    # Add assistant message to history
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": formatted_answer,
                        "metadata": metadata
                    })
                    
                    # Rerun to display new message
                    st.rerun()
                    
                else:
                    error_msg = f"❌ Error: {result.get('error', 'Unknown error')}"
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": error_msg
                    })
                    st.rerun()
                    
            except Exception as e:
                error_msg = f"❌ Error processing query: {str(e)}"
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_msg
                })
                st.error(error_msg)
                logger.error(f"Streamlit processing error: {e}")


if __name__ == "__main__":
    main()
