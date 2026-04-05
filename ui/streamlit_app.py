import streamlit as st
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

st.set_page_config(
    page_title="Agentic RAG – Financial Intelligence",
    layout="wide",
)

st.title("📊 Agentic RAG – Enterprise Financial Intelligence")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    ["Chatbot", "Analysis", "Upload Documents", "Dashboard"],
)

if page == "Chatbot":
    from ui.pages.chatbot import render_chatbot
    render_chatbot()

elif page == "Analysis":
    from ui.pages.analysis import render_analysis
    render_analysis()

elif page == "Upload Documents":
    from ui.pages.upload import render_upload
    render_upload()

elif page == "Dashboard":
    from ui.pages.dashboard import render_dashboard
    render_dashboard()
