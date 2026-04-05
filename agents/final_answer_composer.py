import re
from crewai import Agent, Task, Crew
from config.settings import OPENAI_MODEL


class FinalAnswerComposerAgent:
    """
    Converts verbose analysis into a clean, structured final answer
    while STRICTLY preserving all numeric facts and quantities.
    """

    def __init__(self):
        self.agent = Agent(
            role="Final Answer Composer",
            goal=(
                "Produce a concise, executive-ready final answer that "
                "faithfully preserves all numeric facts from the analysis."
            ),
            backstory=(
                "You are an expert financial communicator. "
                "You NEVER generalize or remove numbers. "
                "If a number appears in the analysis, it must appear "
                "in the final answer."
            ),
            llm=OPENAI_MODEL,
            verbose=False,
        )

    def _extract_required_count(self, question: str) -> int | None:
        match = re.search(r"\b(\d+)\b", question)
        return int(match.group(1)) if match else None

    def compose(self, user_question: str, analysis_text: str):
        required_count = self._extract_required_count(user_question)

        count_instruction = ""
        if required_count:
            count_instruction = (
                f"\nIMPORTANT:\n"
                f"- You MUST return EXACTLY {required_count} distinct items.\n"
                f"- Do NOT merge items.\n"
            )

        task = Task(
            description=(
                "You are given:\n"
                "1. A user's question\n"
                "2. A verbose, source-grounded financial analysis with numeric data\n\n"
                "Your job is to produce a FINAL ANSWER that:\n"
                "- Directly answers the user's question\n"
                "- Uses a numbered list\n"
                "- Preserves ALL numeric values exactly as stated\n"
                "- EXPLAINS the significance of each numeric change\n"
                "- Discusses implications, not just restates figures\n"
                "- Uses the SAME numbers when explaining impact\n"
                "- Does NOT introduce new facts\n"
                "- Does NOT use vague language like 'strong' or 'weak'\n\n"
                "DEPTH REQUIREMENT:\n"
                "- Each item must contain:\n"
                "  • The numeric fact\n"
                "  • What changed (direction and magnitude)\n"
                "  • Why it matters (business impact)\n\n"
                f"{count_instruction}\n"
                "USER QUESTION:\n"
                f"{user_question}\n\n"
                "ANALYSIS:\n"
                f"{analysis_text}\n\n"
                "FINAL ANSWER (DETAILED, NUMERIC, EXECUTIVE-LEVEL):"
            ),
            expected_output=(
                "A detailed, multi-sentence numbered list where each item explains "
                "the implications of the numeric data."
            ),
            agent=self.agent,
        )

        crew = Crew(
            agents=[self.agent],
            tasks=[task],
            verbose=False,
        )

        return crew.kickoff()

