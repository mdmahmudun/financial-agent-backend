from crewai import Agent, Task, Crew
from config.settings import OPENAI_MODEL


class ValidatorAgent:
    def __init__(self):
        self.agent = Agent(
            role="AI Output Validator",
            goal=(
                "Verify that analytical outputs are fully grounded in the provided source text. "
                "Identify unsupported or hallucinated claims."
            ),
            backstory=(
                "You are a strict validation agent responsible for quality assurance in an "
                "enterprise AI system. You do not add new insights. You only verify factual "
                "grounding against source documents."
            ),
            llm=OPENAI_MODEL,
            verbose=True,
        )

    def validate(self, analysis_output: str, source_context: str):
        """
        Validates whether the analysis_output is fully supported
        by the source_context.
        """

        task = Task(
            description=(
                "You are given:\n\n"
                "1. An ANALYSIS OUTPUT produced by another AI agent\n"
                "2. The SOURCE CONTEXT used to produce that output\n\n"
                "Your task is to:\n"
                "- Check each claim in the analysis output\n"
                "- Verify whether it is explicitly supported by the source context\n"
                "- Flag any unsupported, speculative, or hallucinated claims\n\n"
                "DO NOT add new information.\n"
                "DO NOT rewrite the analysis.\n\n"
                "ANALYSIS OUTPUT:\n"
                f"{analysis_output}\n\n"
                "SOURCE CONTEXT:\n"
                f"{source_context}"
            ),
            expected_output=(
                "Validation Report with:\n"
                "- Overall Verdict: PASS or FAIL\n"
                "- List of Supported Claims\n"
                "- List of Unsupported or Questionable Claims (if any)\n"
                "- Brief explanation for each flagged issue"
            ),
            agent=self.agent,
        )

        crew = Crew(
            agents=[self.agent],
            tasks=[task],
            verbose=True,
        )

        return crew.kickoff()
