from crewai import Agent, Task, Crew
from agents.validator import ValidatorAgent
from config.settings import OPENAI_MODEL


class ComparativeAnalystAgent:
    """
    Compares already-generated per-company analyses without changing
    the original single-company agents.
    """

    def __init__(self):
        self.agent = Agent(
            role="Senior Comparative Financial Analyst",
            goal=(
                "Compare multiple companies using only the validated per-company analyses provided. "
                "Produce a clear, side-by-side comparison without inventing facts."
            ),
            backstory=(
                "You are a senior comparative analyst specializing in multi-company benchmarking. "
                "You compare risks, financial performance, and strategy using only supplied evidence."
            ),
            llm=OPENAI_MODEL,
            verbose=True,
        )

    def compare_companies(self, companies: list[str], comparison_focus: str, company_outputs: dict):
        sections = []
        for company in companies:
            payload = company_outputs.get(company, {})
            sections.append(
                f"COMPANY: {company}\n"
                f"RISK ANALYSIS:\n{payload.get('risk', 'Not provided')}\n\n"
                f"FINANCIAL ANALYSIS:\n{payload.get('financial', 'Not provided')}\n\n"
                f"STRATEGY ANALYSIS:\n{payload.get('strategy', 'Not provided')}"
            )

        combined_context = "\n\n" + ("\n\n" + "=" * 80 + "\n\n").join(sections)

        focus_instruction = {
            "risk": "Focus primarily on comparing risk exposure, categories, severity, and business implications.",
            "financial": "Focus primarily on comparing financial performance, revenue trends, profitability, margins, and outlook.",
            "strategy": "Focus primarily on comparing strategic positioning, implications, recommendations, and open questions.",
            "general": "Provide a balanced comparison across the most important available dimensions."
        }.get(comparison_focus or "general", "Provide a balanced comparison across the most important available dimensions.")

        task = Task(
            description=(
                "You are given precomputed per-company analyses for multiple companies.\n\n"
                "Your job is to compare them side by side.\n\n"
                "RULES:\n"
                "- Use ONLY the supplied analyses\n"
                "- Do NOT introduce external facts\n"
                "- Do NOT attribute one company's facts to another company\n"
                "- Be explicit about which company each point belongs to\n"
                "- If the evidence is insufficient for a conclusion, say so clearly\n\n"
                f"COMPARISON FOCUS:\n{focus_instruction}\n\n"
                "Return a structured comparison with:\n"
                "1. Comparison Overview\n"
                "2. Company-by-Company Highlights\n"
                "3. Key Similarities\n"
                "4. Key Differences\n"
                "5. Bottom-Line Comparative Takeaway\n\n"
                f"INPUT ANALYSES:\n{combined_context}"
            ),
            expected_output=(
                "A grounded, structured multi-company comparison with clear attribution to each company."
            ),
            agent=self.agent,
        )

        crew = Crew(
            agents=[self.agent],
            tasks=[task],
            verbose=True,
        )

        comparison_output = crew.kickoff()

        validator = ValidatorAgent()
        validation_report = validator.validate(
            analysis_output=comparison_output,
            source_context=combined_context,
        )

        return {
            "comparison": comparison_output,
            "validation": validation_report,
            "comparison_focus": comparison_focus,
            "companies": companies,
        }