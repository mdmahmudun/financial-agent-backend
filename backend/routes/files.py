from fastapi import APIRouter, File, HTTPException, UploadFile

from backend.schemas import UploadResponse
from backend.services import get_agent_service


router = APIRouter(prefix="/files", tags=["files"])


@router.post("/upload", response_model=UploadResponse)
async def upload_pdf(file: UploadFile = File(...)):
    try:
        if not file.filename.lower().endswith(".pdf"):
            raise HTTPException(status_code=400, detail="Only PDF files are allowed.")

        content = await file.read()

        service = get_agent_service()
        return service.save_uploaded_pdf(
            filename=file.filename,
            data=content,
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))