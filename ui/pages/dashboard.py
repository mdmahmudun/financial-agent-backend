import streamlit as st

from ui.api_client import get_api_client


def render_dashboard():
    st.header("📊 System Dashboard")

    api = get_api_client()

    try:
        health = api.health()
        status = api.system_status()
    except Exception as e:
        st.error(f"Backend unavailable: {str(e)}")
        return

    st.subheader("Backend Health")
    if health.get("status") == "ok":
        st.success("Backend is online")
    else:
        st.error("Backend health check failed")

    st.subheader("Vector Store Status")
    if status.get("chroma_exists"):
        st.success("ChromaDB detected")
        st.write("Files:", status.get("chroma_files", []))
    else:
        st.error("ChromaDB not found")

    st.subheader("System Notes")
    st.markdown(
        f"""
        - Supported companies: {", ".join(status.get("supported_companies", []))}
        - Supported intents: {", ".join(status.get("supported_intents", []))}
        - Uploaded private PDFs: {status.get("uploaded_pdf_count", 0)}
        """
    )