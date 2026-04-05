from crewai import Agent, Task, Crew
from retrieval.retriever import Retriever
from retrieval.filters import SEC_DOCUMENT_TYPES
from config.settings import OPENAI_MODEL
from agents.validator import ValidatorAgent


class RiskAnalystAgent:
    def __init__(self):
        self.retriever = Retriever(collection_name="public_knowledge")

        self.agent = Agent(
            role="Senior Risk Analyst",
            goal=(
                "Identify, categorize, and prioritize material risks disclosed "
                "in public company SEC filings."
            ),
            backstory=(
                "You are a senior financial risk analyst with deep expertise in "
                "SEC disclosures, regulatory risk, operational risk, and financial risk. "
                "You NEVER invent risks and rely strictly on provided filing excerpts."
            ),
            llm=OPENAI_MODEL,
            verbose=True,
        )

    def analyze_company_risks(self, company: str):
        retrieval_query = (
            "What are the most significant risk factors disclosed by the company? "
            "Focus on material business, regulatory, financial, and operational risks."
        )

        retrieved_chunks = self.retriever.retrieve(
            query=retrieval_query,
            company=company,
            document_types=SEC_DOCUMENT_TYPES,
            top_k=8,
        )

        if not retrieved_chunks:
            return "No relevant SEC risk disclosures found."

        source_context = "\n\n".join(
            f"[{chunk['metadata']['document_type']}]\n{chunk['text']}"
            for chunk in retrieved_chunks
        )

        task = Task(
            description=(
                "Using ONLY the SEC filing excerpts below, perform the following:\n\n"
                "1. Identify key risk factors explicitly disclosed\n"
                "2. Group similar risks under clear categories\n"
                "3. Prioritize risks by potential impact\n"
                "4. Explain why each risk matters to the business\n\n"
                "DO NOT introduce risks not present in the text.\n\n"
                f"SEC EXCERPTS:\n{source_context}"
            ),
            expected_output=(
                "A structured risk assessment with:\n"
                "- Risk Category\n"
                "- Risk Description\n"
                "- Why It Matters\n"
                "- Relative Priority (High / Medium / Low)"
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
