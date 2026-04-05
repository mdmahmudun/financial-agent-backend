from enum import Enum


class TaskType(str, Enum):
    RISK_ANALYSIS = "risk_analysis"
    FINANCIAL_ANALYSIS = "financial_analysis"
    STRATEGY_BRIEF = "strategy_brief"
    COMPARISON_ANALYSIS = "comparison_analysis"