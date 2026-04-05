import streamlit as st

from ui.api_client import get_api_client


def render_upload():
    st.header("📤 Upload Private Documents")

    st.markdown(
        """
        Upload internal or private PDF documents.
        The file will be sent to the backend and stored there.
        """
    )

    api = get_api_client()

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"],
    )

    if uploaded_file and st.button("Upload"):
        with st.spinner("Uploading file..."):
            try:
                response = api.upload_pdf(uploaded_file)
                st.success(response["message"])
                st.caption(response["saved_to"])
            except Exception as e:
                st.error(f"Error: {str(e)}")