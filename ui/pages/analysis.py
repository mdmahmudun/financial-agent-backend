import streamlit as st

from ui.api_client import get_api_client


def render_analysis():
    st.header("📊 Company Analysis")

    api = get_api_client()

    tab1, tab2 = st.tabs(["Single Company", "Comparison"])

    with tab1:
        company = st.selectbox("Select Company", ["AAPL", "MSFT", "TSLA"])

        col1, col2, col3 = st.columns(3)

        if col1.button("Risk Analysis"):
            with st.spinner("Analyzing risks..."):
                try:
                    response = api.risk_analysis(company)
                    st.subheader("✅ Risk Analysis")
                    st.markdown(response["final_answer"])
                except Exception as e:
                    st.error(f"Error: {str(e)}")

        if col2.button("Financial Analysis"):
            with st.spinner("Analyzing financials..."):
                try:
                    response = api.financial_analysis(company)
                    st.subheader("✅ Financial Analysis")
                    st.markdown(response["final_answer"])
                except Exception as e:
                    st.error(f"Error: {str(e)}")

        if col3.button("Strategy Brief"):
            with st.spinner("Preparing strategy brief..."):
                try:
                    response = api.strategy_brief(company)
                    st.subheader("✅ Strategy Brief")
                    st.markdown(response["final_answer"])
                except Exception as e:
                    st.error(f"Error: {str(e)}")

    with tab2:
        companies = st.multiselect(
            "Select companies to compare",
            ["AAPL", "MSFT", "TSLA"],
            default=["AAPL", "MSFT"],
        )

        comparison_focus = st.selectbox(
            "Comparison Focus",
            ["general", "financial", "risk", "strategy"],
        )

        question = st.text_input(
            "Optional comparison question",
            placeholder="e.g. Compare AAPL and MSFT financially",
        )

        if st.button("Run Comparison"):
            if len(companies) < 2:
                st.warning("Please select at least two companies.")
            else:
                with st.spinner("Running comparison..."):
                    try:
                        response = api.compare_companies(
                            companies=companies,
                            comparison_focus=comparison_focus,
                            question=question or None,
                        )

                        st.subheader("✅ Comparison Result")
                        st.markdown(response["final_answer"])

                    except Exception as e:
                        st.error(f"Error: {str(e)}")