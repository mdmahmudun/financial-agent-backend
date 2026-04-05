from tasks.task_definitions import TaskType
from agents.risk_analyst import RiskAnalystAgent
from agents.financial_analyst import FinancialAnalystAgent
from agents.strategy_consultant import StrategyConsultantAgent
from agents.comparative_analyst import ComparativeAnalystAgent

from openai import OpenAI
from config.settings import OPENAI_MODEL

client = OpenAI()


def condense_analysis(analysis_text) -> str:
    """
    Reduce verbose agent output into a compact, numeric-rich factual summary.
    """

    if analysis_text is None:
        return ""

    if not isinstance(analysis_text, str):
        analysis_text = str(analysis_text)

    if len(analysis_text) < 1500:
        return analysis_text

    prompt = (
        "You are given a long, verbose financial analysis containing facts, "
        "numbers, metrics, and reasoning.\n\n"
        "Your task:\n"
        "- Extract ONLY the key facts and numeric data\n"
        "- Preserve ALL important numbers (revenues, margins, growth rates, EPS, cash flow)\n"
        "- Remove repetition, filler, and step-by-step reasoning\n"
        "- Output a concise, structured summary using bullet points\n"
        "- Do NOT introduce new information\n\n"
        "VERBOSE ANALYSIS:\n"
        f"{analysis_text}\n\n"
        "CONDENSED FACTUAL SUMMARY:"
    )

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return response.choices[0].message.content.strip()


class TaskRouter:
    """
    Central orchestration layer for agent-based tasks.
    """

    def __init__(self):
        self.risk_agent = RiskAnalystAgent()
        self.financial_agent = FinancialAnalystAgent()
        self.strategy_agent = StrategyConsultantAgent()
        self.comparative_agent = ComparativeAnalystAgent()

    def run_task(
        self,
        task_type: TaskType,
        companies: list[str],
        comparison_focus: str | None = None,
    ):
        """
        Entry point for executing a task.
        """

        if task_type == TaskType.RISK_ANALYSIS:
            self._require_single_company(task_type, companies)
            return self._run_risk_analysis(companies[0])

        if task_type == TaskType.FINANCIAL_ANALYSIS:
            self._require_single_company(task_type, companies)
            return self._run_financial_analysis(companies[0])

        if task_type == TaskType.STRATEGY_BRIEF:
            self._require_single_company(task_type, companies)
            return self._run_strategy_brief(companies[0])

        if task_type == TaskType.COMPARISON_ANALYSIS:
            if len(companies) < 2:
                raise ValueError("Comparison analysis requires at least two companies.")
            return self._run_comparison_analysis(companies, comparison_focus or "general")

        raise ValueError(f"Unsupported task type: {task_type}")

    def _require_single_company(self, task_type: TaskType, companies: list[str]):
        if len(companies) != 1:
            raise ValueError(f"{task_type.value} requires exactly one company.")

    def _run_risk_analysis(self, company: str):
        return self.risk_agent.analyze_company_risks(company=company)

    def _run_financial_analysis(self, company: str):
        return self.financial_agent.analyze_financials(company=company)

    def _run_strategy_brief(self, company: str):
        risk_result = self.risk_agent.analyze_company_risks(company=company)
        financial_result = self.financial_agent.analyze_financials(company=company)

        condensed_risk = condense_analysis(risk_result["analysis"])
        condensed_financial = condense_analysis(financial_result["analysis"])

        strategy_result = self.strategy_agent.prepare_strategy_brief(
            company=company,
            risk_analysis=condensed_risk,
            financial_analysis=condensed_financial,
        )

        return {
            "risk": risk_result,
            "financial": financial_result,
            "strategy": strategy_result,
        }

    def _run_comparison_analysis(self, companies: list[str], comparison_focus: str):
        company_outputs = {}

        for company in companies:
            company_outputs[company] = self._build_company_comparison_payload(
                company=company,
                comparison_focus=comparison_focus,
            )

        return self.comparative_agent.compare_companies(
            companies=companies,
            comparison_focus=comparison_focus,
            company_outputs=company_outputs,
        )

    def _build_company_comparison_payload(self, company: str, comparison_focus: str):
        payload = {
            "risk": "Not requested",
            "financial": "Not requested",
            "strategy": "Not requested",
        }

        if comparison_focus == "risk":
            risk_result = self.risk_agent.analyze_company_risks(company=company)
            payload["risk"] = condense_analysis(risk_result["analysis"])
            return payload

        if comparison_focus == "financial":
            financial_result = self.financial_agent.analyze_financials(company=company)
            payload["financial"] = condense_analysis(financial_result["analysis"])
            return payload

        if comparison_focus == "strategy":
            risk_result = self.risk_agent.analyze_company_risks(company=company)
            financial_result = self.financial_agent.analyze_financials(company=company)

            condensed_risk = condense_analysis(risk_result["analysis"])
            condensed_financial = condense_analysis(financial_result["analysis"])

            strategy_result = self.strategy_agent.prepare_strategy_brief(
                company=company,
                risk_analysis=condensed_risk,
                financial_analysis=condensed_financial,
            )

            payload["risk"] = condensed_risk
            payload["financial"] = condensed_financial
            payload["strategy"] = condense_analysis(strategy_result["strategy"])
            return payload

        # general comparison
        risk_result = self.risk_agent.analyze_company_risks(company=company)
        financial_result = self.financial_agent.analyze_financials(company=company)

        payload["risk"] = condense_analysis(risk_result["analysis"])
        payload["financial"] = condense_analysis(financial_result["analysis"])
        return payload