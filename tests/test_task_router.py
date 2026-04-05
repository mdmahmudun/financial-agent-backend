from tasks.task_router import TaskRouter
from tasks.task_definitions import TaskType


def run_task_router_test():
    router = TaskRouter()
    company = "AAPL"

    print("\n=== RISK ANALYSIS TASK ===\n")
    risk = router.run_task(TaskType.RISK_ANALYSIS, company)
    print(risk)

    print("\n=== FINANCIAL ANALYSIS TASK ===\n")
    financial = router.run_task(TaskType.FINANCIAL_ANALYSIS, company)
    print(financial)

    print("\n=== STRATEGY BRIEF TASK ===\n")
    strategy = router.run_task(TaskType.STRATEGY_BRIEF, company)
    print(strategy["strategy"]["strategy"])


if __name__ == "__main__":
    run_task_router_test()
