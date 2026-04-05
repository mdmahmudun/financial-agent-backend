from agents.risk_analyst import RiskAnalystAgent

def run_risk_agent_test():
    agent = RiskAnalystAgent()

    print("\n=== RUNNING RISK ANALYSIS FOR AAPL ===\n")
    result = agent.analyze_company_risks(company="TSLA")

    print("\n=== ANALYSIS OUTPUT ===\n")
    print(result["analysis"])

    print("\n=== VALIDATION REPORT ===\n")
    print(result["validation"])

if __name__ == "__main__":
    run_risk_agent_test()
