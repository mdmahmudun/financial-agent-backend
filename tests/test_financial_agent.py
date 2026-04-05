from agents.financial_analyst import FinancialAnalystAgent

def run_financial_agent_test():
    agent = FinancialAnalystAgent()

    print("\n=== RUNNING FINANCIAL ANALYSIS FOR AAPL ===\n")
    result = agent.analyze_financials(company="AAPL")

    print("\n=== FINANCIAL ANALYSIS OUTPUT ===\n")
    print(result["analysis"])

    print("\n=== VALIDATION REPORT ===\n")
    print(result["validation"])

if __name__ == "__main__":
    run_financial_agent_test()
