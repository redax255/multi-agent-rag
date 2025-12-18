# Path: /streamlit_app.py
import streamlit as st
import time
from pathlib import Path
from config import Config
from core.debate_orchestrator import DebateOrchestrator
from rag.document_loader import DocumentLoader
from rag.vector_store import VectorStore
from rag.retriever import RAGRetriever

# Page configuration
st.set_page_config(
    page_title="Multi-Agent Debate System",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS with your color palette
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Crimson+Text:wght@400;600;700&display=swap');
    
    .main {
        background-color: #E3E3E3;
        font-family: 'Crimson Text', serif;
    }
    
    .sidebar .sidebar-content {
        background-color: #1B3C53;
        color: white;
    }
    
    .chat-container {
        background-color: white;
        border-radius: 12px;
        padding: 20px;
        margin: 10px 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        border-left: 4px solid #234C6A;
    }
    
    .user-message {
        background-color: #456882;
        color: white;
        padding: 12px 16px;
        border-radius: 18px 18px 4px 18px;
        margin: 10px 0;
        max-width: 80%;
        margin-left: auto;
        font-family: 'Crimson Text', serif;
    }
    
    .agent-message {
        background-color: white;
        color: #1B3C53;
        padding: 12px 16px;
        border-radius: 18px 18px 18px 4px;
        margin: 10px 0;
        max-width: 80%;
        border: 1px solid #234C6A;
        font-family: 'Crimson Text', serif;
    }
    
    .agent-name {
        font-weight: 600;
        color: #234C6A;
        margin-bottom: 5px;
        font-size: 14px;
    }
    
    .stTextInput > label {
        display: none !important;
    }
    
    .stTextInput > div > div > input {
        height: 48px !important;
        border-radius: 8px;
        border: 2px solid #456882;
        font-family: 'Crimson Text', serif;
    }
    
    .stButton > button {
        height: 48px !important;
        background-color: #234C6A;
        color: white;
        border: none;
        border-radius: 8px;
        font-family: 'Crimson Text', serif;
        font-weight: 600;
        min-width: 100px;
    }
    
    .stButton > button:hover {
        background-color: #1B3C53;
    }
    
    .stTextArea textarea {
        border-radius: 8px;
        border: 2px solid #456882;
        font-family: 'Crimson Text', serif;
    }
    
    h1, h2, h3 {
        font-family: 'Crimson Text', serif;
        color: #1B3C53;
    }
    
    /* Alignement des colonnes */
    .element-container:has(> .stTextInput) {
        display: flex;
        align-items: flex-end;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'orchestrator' not in st.session_state:
    st.session_state.orchestrator = None
if 'vector_store' not in st.session_state:
    st.session_state.vector_store = None

def initialize_rag():
    """Initialize RAG system with ONLY uploaded documents"""
    # Always create fresh vector store
    vector_store = VectorStore()
    
    # Load ONLY from upload directory
    data_dir = Path("data/documents")
    if data_dir.exists():
        loader = DocumentLoader()
        files = list(data_dir.glob("*.txt")) + list(data_dir.glob("*.pdf"))
        if files:
            documents = loader.load_documents([str(f) for f in files])
            vector_store.add_documents(documents)
            st.sidebar.info(f"📚 {len(documents)} document(s) chargé(s)")
    
    return RAGRetriever(vector_store)

def main():
    # Header
    st.markdown("""
    <div style="text-align: center; padding: 2rem 0; background: linear-gradient(135deg, #1B3C53 0%, #234C6A 100%); margin: -1rem -1rem 2rem -1rem; color: white;">
        <h1 style="color: white; margin: 0; font-size: 2.5rem;">Système Multi-Agent</h1>
        <p style="color: #E3E3E3; margin: 0.5rem 0 0 0; font-size: 1.2rem;">Débats Intelligents Alimentés par IA</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### ⚙️ Configuration")
        
        # API Key check
        if not Config.GROQ_API_KEY or Config.GROQ_API_KEY == "your_groq_api_key_here":
            st.error("🔑 Clé API Groq manquante")
            return
        else:
            st.success("🔑 API configurée")
        
        st.markdown("### 📁 Documents")
        
        # File uploader
        uploaded_files = st.file_uploader(
            "Uploadez vos documents",
            type=['txt', 'pdf'],
            accept_multiple_files=True,
            help="Documents pour alimenter le débat"
        )
        
        if uploaded_files:
            # Clear old data directory
            data_dir = Path("data/documents")
            if data_dir.exists():
                import shutil
                shutil.rmtree(data_dir)
            data_dir.mkdir(parents=True, exist_ok=True)
            
            # Save new uploaded files
            for uploaded_file in uploaded_files:
                file_path = data_dir / uploaded_file.name
                with open(file_path, "wb") as f:
                    f.write(uploaded_file.getvalue())
            
            st.success(f"📄 {len(uploaded_files)} nouveau(x) fichier(s)")
            
            # Force reset vector store
            st.session_state.vector_store = None
            if 'orchestrator' in st.session_state:
                del st.session_state['orchestrator']
    
    # Main chat interface
    st.markdown("### Chat Multi-Agent")
    
    # Chat container
    chat_container = st.container()
    
    # Display messages
    with chat_container:
        for message in st.session_state.messages:
            if message["role"] == "user":
                st.markdown(f"""
                <div class="user-message">
                    {message["content"]}
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="agent-message">
                    <div class="agent-name">{message["agent"]}</div>
                    {message["content"]}
                </div>
                """, unsafe_allow_html=True)
    
    # Input area avec form pour alignement parfait
    with st.form("chat_form", clear_on_submit=True):
        col1, col2 = st.columns([4, 1])
        
        with col1:
            user_input = st.text_input(
                "Question",
                placeholder="Posez votre question pour débat...",
                key="user_input_form",
                label_visibility="hidden"
            )
        
        with col2:
            send_button = st.form_submit_button("Envoyer", use_container_width=True)
    
    # Process user input
    if send_button and user_input:
        # Add user message
        st.session_state.messages.append({
            "role": "user", 
            "content": user_input
        })
        
        # Start debate
        with st.spinner("Débat en cours..."):
            try:
                retriever = initialize_rag()
                orchestrator = DebateOrchestrator(retriever)
                result = orchestrator.start_debate(user_input)
                
                if result["success"]:
                    # Add agent messages
                    for msg in result["messages"]:
                        agent_name = msg.get("name", "Agent")
                        content = msg.get("content", "")
                        
                        st.session_state.messages.append({
                            "role": "agent",
                            "agent": agent_name,
                            "content": content
                        })
                else:
                    st.error(f"Erreur: {result['error']}")
                    
            except Exception as e:
                st.error(f"Erreur: {str(e)}")
        
        # Rerun to show new messages
        st.rerun()
    
    # Clear chat button
    if st.button("Nouveau Chat"):
        st.session_state.messages = []
        st.rerun()

if __name__ == "__main__":
    main()