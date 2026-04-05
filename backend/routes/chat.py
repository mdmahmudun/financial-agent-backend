from fastapi import APIRouter, HTTPException

from backend.schemas import ChatRequest, ChatResponse
from backend.services import get_agent_service


router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        service = get_agent_service()
        return service.chat(request.message)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))