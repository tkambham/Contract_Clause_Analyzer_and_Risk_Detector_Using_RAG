import streamlit as st
from chat_session import ContractChatSession
from config import ROTATING_QUOTES
import random
from config import ROTATING_QUOTES

st.set_page_config(
    page_title="Contract Analyzer Chatbot",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .rotating-quote {
        text-align: center;
        font-size: 1.2rem;
        color: #666;
        font-style: italic;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    }
    </style>
""", unsafe_allow_html=True)

if 'chat_session' not in st.session_state:
    st.session_state.chat_session = ContractChatSession()

if 'messages' not in st.session_state:
    st.session_state.messages = []

if 'rotating_quote' not in st.session_state:
    st.session_state.rotating_quote = random.choice(ROTATING_QUOTES)

st.markdown('<div class="main-header">Contract Clause Analyzer</div>', unsafe_allow_html=True)

with st.sidebar:
    st.header("Navigation")
    
    st.subheader("Example Prompts")
    
    example_clauses = {
        "Termination Clause": "Analyze: 'Either party may terminate with 30 days notice.'",
        "Duration Clause": "Analyze: 'This agreement lasts three years unless extended.'",
        "Liability Clause": "Analyze: 'Company not liable for indirect damages.'",
    }
    
    for label, text in example_clauses.items():
        if st.button(label, key=f"ex_{label}", use_container_width=True):
            st.session_state.pending_message = text
            st.rerun()
    
    st.divider()
    
    st.subheader("Common Follow-ups")
    
    follow_ups = [
        "What are the risks?",
        "Industry standard?",
        "How to negotiate?",
        "Simpler explanation?",
        "Safer alternatives?"
    ]
    
    for question in follow_ups:
        if st.button(question, key=f"fup_{question}", use_container_width=True):
            st.session_state.pending_message = question
            st.rerun()
    
    st.divider()
    
    if st.button("Clear Conversation", use_container_width=True):
        st.session_state.chat_session.clear_history()
        st.session_state.messages = []
        st.rerun()

st.divider()

st.markdown(f'<div class="rotating-quote">{st.session_state.rotating_quote}</div>', unsafe_allow_html=True)

st.divider()

chat_container = st.container()

with chat_container:
    if st.session_state.messages:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
    else:
        with st.chat_message("assistant"):
            st.markdown("""
            Welcome! I'm your Contract Clause Analyzer.
            
            I can help you:
            - Analyze contract clauses for risks
            - Explain legal terms in simple language
            - Compare clauses to industry standards
            - Suggest safer alternatives
            
            Get started by pasting a contract clause below or try an example from the sidebar.
            """)

if 'pending_message' in st.session_state:
    prompt = st.session_state.pending_message
    del st.session_state.pending_message
else:
    prompt = None

user_input = st.chat_input("Type your question or paste a contract clause...")

if user_input:
    prompt = user_input

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        try:
            with st.spinner("Analyzing..."):
                response = st.session_state.chat_session.ask(prompt)
            
            message_placeholder.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
            
        except Exception as e:
            error_msg = f"Error: {str(e)}\n\nPlease try again or clear the conversation."
            message_placeholder.error(error_msg)
            st.session_state.messages.append({"role": "assistant", "content": error_msg})
