from agents.risk_analyst import RiskAnalystAgent
from agents.financial_analyst import FinancialAnalystAgent
from agents.strategy_consultant import StrategyConsultantAgent


def run_strategy_agent_test():
    company = "AAPL"

    print("\n=== RUNNING RISK ANALYSIS ===\n")
    risk_agent = RiskAnalystAgent()
    risk_result = risk_agent.analyze_company_risks(company=company)

    print("\n=== RUNNING FINANCIAL ANALYSIS ===\n")
    financial_agent = FinancialAnalystAgent()
    financial_result = financial_agent.analyze_financials(company=company)

    print("\n=== RUNNING STRATEGY CONSULTANT ===\n")
    strategy_agent = StrategyConsultantAgent()
    strategy_result = strategy_agent.prepare_strategy_brief(
        company=company,
        risk_analysis=risk_result["analysis"],
        financial_analysis=financial_result["analysis"],
    )

    print("\n=== STRATEGY BRIEF ===\n")
    print(strategy_result["strategy"])

    print("\n=== VALIDATION REPORT ===\n")
    print(strategy_result["validation"])


if __name__ == "__main__":
    run_strategy_agent_test()
