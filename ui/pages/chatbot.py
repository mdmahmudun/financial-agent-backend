import streamlit as st

from ui.api_client import get_api_client


def render_chatbot():
    st.header("💬 Financial Chatbot")

    api = get_api_client()

    user_input = st.text_input(
        "Ask a question (e.g. 'Compare AAPL and MSFT financially')"
    )

    if st.button("Run") and user_input:
        with st.spinner("Thinking..."):
            try:
                response = api.chat(user_input)

                st.markdown("### ✅ Final Answer")
                st.markdown(response["final_answer"])

            except Exception as e:
                st.error(f"Error: {str(e)}")