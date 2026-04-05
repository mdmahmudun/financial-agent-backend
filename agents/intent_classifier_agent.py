import json
from crewai import Agent, Task, Crew
from tasks.task_definitions import TaskType
from config.settings import OPENAI_MODEL


class IntentClassifierAgent:
    """
    Uses an LLM to classify user intent and resolve one or more companies
    in a bounded, JSON-only step.
    """

    ALLOWED_COMPANIES = {"AAPL", "MSFT", "TSLA"}
    ALLOWED_INTENTS = {t.value for t in TaskType}
    ALLOWED_COMPARISON_FOCUS = {"risk", "financial", "strategy", "general"}

    def __init__(self):
        self.agent = Agent(
            role="Intent and Entity Classifier",
            goal=(
                "Classify the user's financial query into a supported intent, "
                "identify all supported company tickers mentioned, and return strict JSON only."
            ),
            backstory=(
                "You are a deterministic classifier for a financial AI system. "
                "You never invent intents, companies, or unsupported fields."
            ),
            llm=OPENAI_MODEL,
            verbose=False,
        )

    def classify(self, user_input: str) -> dict:
        task = Task(
            description=(
                "You are an intent classifier for a financial AI system.\n\n"
                "You MUST return VALID JSON ONLY.\n"
                "Do NOT include markdown, explanations, or extra text.\n\n"
                "Supported intents:\n"
                "- risk_analysis\n"
                "- financial_analysis\n"
                "- strategy_brief\n"
                "- comparison_analysis\n\n"
                "Supported companies:\n"
                "- AAPL\n"
                "- MSFT\n"
                "- TSLA\n\n"
                "Supported comparison_focus values:\n"
                "- risk\n"
                "- financial\n"
                "- strategy\n"
                "- general\n\n"
                "RULES:\n"
                "1. Always return EXACTLY this schema:\n"
                '{\n'
                '  "intent": "<supported_intent>",\n'
                '  "companies": ["<AAPL|MSFT|TSLA>", "..."],\n'
                '  "comparison_focus": "<risk|financial|strategy|general|null>"\n'
                '}\n\n'
                "2. For single-company questions, return exactly one company in the companies list.\n"
                "3. For multi-company comparison questions, return all mentioned supported companies.\n"
                "4. Use comparison_analysis only when the user is asking to compare two or more companies.\n"
                "5. For single-company questions, comparison_focus should be null.\n"
                "6. For comparison questions:\n"
                "   - use 'risk' if the user asks about risks\n"
                "   - use 'financial' if the user asks about financials, earnings, revenue, margins, profitability, or performance\n"
                "   - use 'strategy' if the user asks about strategy, outlook, positioning, recommendations, or implications\n"
                "   - use 'general' if comparison is requested but no clear focus is given\n"
                "7. Do not invent unsupported companies.\n\n"
                "USER INPUT:\n"
                f"{user_input}\n"
            ),
            expected_output=(
                'A VALID JSON object with exactly three keys: '
                '"intent", "companies", and "comparison_focus". No extra text.'
            ),
            agent=self.agent,
            output_file="intent_output.json",
        )

        crew = Crew(
            agents=[self.agent],
            tasks=[task],
            verbose=False,
        )

        crew.kickoff()

        try:
            with open("intent_output.json", "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as e:
            raise ValueError(f"Failed to read intent JSON: {e}")

        intent = str(data.get("intent", "")).strip().lower()
        companies = data.get("companies", [])
        comparison_focus = data.get("comparison_focus", None)

        if not isinstance(companies, list):
            raise ValueError("Invalid companies format returned. Expected a list.")

        normalized_companies = []
        for company in companies:
            company_norm = str(company).strip().upper()
            if company_norm not in self.ALLOWED_COMPANIES:
                raise ValueError(f"Unsupported company returned: {company_norm}")
            if company_norm not in normalized_companies:
                normalized_companies.append(company_norm)

        if intent not in self.ALLOWED_INTENTS:
            raise ValueError(f"Invalid intent returned: {intent}")

        if not normalized_companies:
            raise ValueError("No supported companies were returned.")

        if comparison_focus is None:
            normalized_focus = None
        else:
            normalized_focus = str(comparison_focus).strip().lower()
            if normalized_focus == "null":
                normalized_focus = None

        if normalized_focus is not None and normalized_focus not in self.ALLOWED_COMPARISON_FOCUS:
            raise ValueError(f"Invalid comparison_focus returned: {normalized_focus}")

        if intent == TaskType.COMPARISON_ANALYSIS.value and len(normalized_companies) < 2:
            raise ValueError("comparison_analysis requires at least two companies.")

        if intent != TaskType.COMPARISON_ANALYSIS.value and len(normalized_companies) != 1:
            raise ValueError("Single-company intents must return exactly one company.")

        if intent != TaskType.COMPARISON_ANALYSIS.value:
            normalized_focus = None

        return {
            "intent": TaskType(intent),
            "companies": normalized_companies,
            "comparison_focus": normalized_focus,
        }