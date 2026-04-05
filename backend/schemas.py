from typing import Any, Literal, Optional

from pydantic import BaseModel, Field


SupportedCompany = Literal["AAPL", "MSFT", "TSLA"]
ComparisonFocus = Literal["risk", "financial", "strategy", "general"]


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)


class ChatResponse(BaseModel):
    final_answer: str
    details: Optional[str] = None
    validation: Optional[Any] = None
    classification: Optional[dict] = None


class SingleAnalysisRequest(BaseModel):
    company: SupportedCompany


class ComparisonRequest(BaseModel):
    companies: list[SupportedCompany]
    comparison_focus: ComparisonFocus = "general"
    question: Optional[str] = None


class AnalysisResponse(BaseModel):
    task_type: str
    company: Optional[str] = None
    companies: Optional[list[str]] = None
    comparison_focus: Optional[str] = None
    final_answer: str
    validation: Optional[Any] = None


class HealthResponse(BaseModel):
    status: str


class SystemStatusResponse(BaseModel):
    backend: str
    chroma_exists: bool
    chroma_files: list[str]
    supported_companies: list[str]
    supported_intents: list[str]
    uploaded_pdf_count: int


class UploadResponse(BaseModel):
    filename: str
    saved_to: str
    message: str