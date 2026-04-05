from fastapi import APIRouter

from backend.schemas import HealthResponse, SystemStatusResponse
from backend.services import get_agent_service


router = APIRouter(tags=["system"])


@router.get("/health", response_model=HealthResponse)
def health():
    return {"status": "ok"}


@router.get("/system/status", response_model=SystemStatusResponse)
def system_status():
    service = get_agent_service()
    return service.system_status()