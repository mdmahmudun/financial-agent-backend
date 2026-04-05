from crewai import Agent, Task, Crew
from agents.validator import ValidatorAgent
from config.settings import OPENAI_MODEL


class StrategyConsultantAgent:
    def __init__(self):
        self.agent = Agent(
            role="Senior Strategy Consultant",
            goal=(
                "Synthesize risk and financial analyses into clear, actionable "
                "strategic recommendations for executive decision-making."
            ),
            backstory=(
                "You are a senior strategy consultant with experience advising "
                "Fortune 500 executives. You focus on clarity, trade-offs, "
                "and actionable insights. You do not invent facts."
            ),
            llm=OPENAI_MODEL,
            verbose=True,
        )

    def prepare_strategy_brief(
        self,
        company: str,
        risk_analysis: str,
        financial_analysis: str,
    ):
        """
        Creates a strategy brief based on validated risk and financial inputs.
        """

        combined_context = (
            f"COMPANY: {company}\n\n"
            "RISK ANALYSIS:\n"
            f"{risk_analysis}\n\n"
            "FINANCIAL ANALYSIS:\n"
            f"{financial_analysis}"
        )

        task = Task(
            description=(
                "Using ONLY the risk analysis and financial analysis provided below, "
                "prepare a concise executive-level strategy brief.\n\n"
                "You MUST return your response under a section titled:\n"
                "FINAL STRATEGY BRIEF\n\n"
                "The brief must include:\n"
                "1. Executive Summary\n"
                "2. Strategic Implications\n"
                "3. Key Risks to Monitor\n"
                "4. Strategic Recommendations\n"
                "5. Open Questions / Unknowns\n\n"
                "DO NOT introduce new facts or external data.\n"
                "DO NOT speculate beyond the provided analyses.\n\n"
                f"INPUT ANALYSES:\n{combined_context}"
            )
,
            expected_output=(
                "A structured strategy brief suitable for executive leadership, "
                "with clear sections and actionable recommendations."
            ),
            agent=self.agent,
        )

        crew = Crew(
            agents=[self.agent],
            tasks=[task],
            verbose=True,
        )

        strategy_output = crew.kickoff()

        # 🔒 OPTIONAL VALIDATION (logic-level validation)
        validator = ValidatorAgent()
        validation_report = validator.validate(
            analysis_output=strategy_output,
            source_context=combined_context,
        )

        return {
            "strategy": strategy_output,
            "validation": validation_report,
        }
