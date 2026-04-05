from crewai import Agent, Task, Crew
from retrieval.retriever import Retriever
from retrieval.filters import FINANCIAL_DOCUMENT_TYPES
from agents.validator import ValidatorAgent
from config.settings import OPENAI_MODEL


class FinancialAnalystAgent:
    def __init__(self):
        self.retriever = Retriever(collection_name="public_knowledge")

        self.agent = Agent(
            role="Senior Financial Analyst",
            goal=(
                "Analyze company earnings calls and financial statements to extract "
                "key financial performance insights and trends."
            ),
            backstory=(
                "You are a senior financial analyst specializing in earnings analysis, "
                "financial statements, and management guidance. You rely strictly on "
                "provided earnings transcripts and financial data."
            ),
            llm=OPENAI_MODEL,
            verbose=True,
        )

    def analyze_financials(self, company: str):
        """
        Main entry point for financial analysis.
        """

        retrieval_query = (
            "Summarize the company's recent financial performance, including revenue trends, "
            "profitability, and management guidance."
        )

        retrieved_chunks = self.retriever.retrieve(
            query=retrieval_query,
            company=company,
            document_types=FINANCIAL_DOCUMENT_TYPES,
            top_k=8,
        )

        if not retrieved_chunks:
            return {
                "analysis": "No relevant earnings or financial data found for the selected company.",
                "validation": {
                    "overall_verdict": "FAIL",
                    "reason": "No source data was retrieved, so analysis could not be validated."
                }
            }


        source_context = "\n\n".join(
            f"[{chunk['metadata']['document_type']}]\n{chunk['text']}"
            for chunk in retrieved_chunks
        )

        task = Task(
            description=(
                "Using ONLY the earnings call transcripts, press releases, and financial data below:\n\n"
                "1. Summarize recent financial performance\n"
                "2. Highlight revenue and profitability trends\n"
                "3. Identify management guidance or outlook\n"
                "4. Note any significant changes vs prior periods\n\n"
                "DO NOT speculate or introduce external information.\n\n"
                f"SOURCE DATA:\n{source_context}"
            ),
            expected_output=(
                "A structured financial analysis including:\n"
                "- Revenue Trends\n"
                "- Profitability / Margins\n"
                "- Management Guidance\n"
                "- Notable Changes or Concerns"
            ),
            agent=self.agent,
        )

        crew = Crew(
            agents=[self.agent],
            tasks=[task],
            verbose=True,
        )

        analysis_output = crew.kickoff()

        # 🔒 VALIDATION STEP
        validator = ValidatorAgent()
        validation_report = validator.validate(
            analysis_output=analysis_output,
            source_context=source_context,
        )

        return {
            "analysis": analysis_output,
            "validation": validation_report,
        }
