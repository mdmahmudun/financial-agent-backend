from fastapi import APIRouter, HTTPException

from backend.schemas import (
    AnalysisResponse,
    ComparisonRequest,
    SingleAnalysisRequest,
)
from backend.services import get_agent_service
from tasks.task_definitions import TaskType


router = APIRouter(prefix="/analysis", tags=["analysis"])


@router.post("/risk", response_model=AnalysisResponse)
def risk_analysis(request: SingleAnalysisRequest):
    try:
        service = get_agent_service()
        return service.analyze_company(TaskType.RISK_ANALYSIS, request.company)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/financial", response_model=AnalysisResponse)
def financial_analysis(request: SingleAnalysisRequest):
    try:
        service = get_agent_service()
        return service.analyze_company(TaskType.FINANCIAL_ANALYSIS, request.company)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/strategy", response_model=AnalysisResponse)
def strategy_brief(request: SingleAnalysisRequest):
    try:
        service = get_agent_service()
        return service.analyze_company(TaskType.STRATEGY_BRIEF, request.company)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/compare", response_model=AnalysisResponse)
def compare_analysis(request: ComparisonRequest):
    try:
        service = get_agent_service()
        return service.compare_companies(
            companies=request.companies,
            comparison_focus=request.comparison_focus,
            question=request.question,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))