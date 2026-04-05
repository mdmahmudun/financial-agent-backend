from functools import lru_cache

from agents.final_answer_composer import FinalAnswerComposerAgent
from chatbot.chatbot_engine import ChatbotEngine
from config.settings import CHROMA_PERSIST_DIR, PRIVATE_DATA_DIR
from tasks.task_definitions import TaskType
from tasks.task_router import TaskRouter


SUPPORTED_COMPANIES = ["AAPL", "MSFT", "TSLA"]


class AgentService:
    """
    Thin service layer that adapts existing project logic into
    API-friendly response shapes.
    """

    def __init__(self):
        self.router = TaskRouter()
        self.chatbot = ChatbotEngine()
        self.composer = FinalAnswerComposerAgent()

    def _to_text(self, value) -> str:
        if value is None:
            return ""

        if isinstance(value, str):
            return value

        if hasattr(value, "raw"):
            return str(value.raw)

        if isinstance(value, dict):
            if "raw" in value:
                return str(value["raw"])
            if "analysis" in value:
                return self._to_text(value["analysis"])
            if "comparison" in value:
                return self._to_text(value["comparison"])
            if "strategy" in value:
                return self._to_text(value["strategy"])

        return str(value)

    def chat(self, message: str) -> dict:
        response = self.chatbot.handle_message(
            user_input=message,
            verbose=False,
        )

        response["final_answer"] = self._to_text(response.get("final_answer"))
        if response.get("details") is not None:
            response["details"] = self._to_text(response.get("details"))

        return response

    def analyze_company(self, task_type: TaskType, company: str) -> dict:
        result = self.router.run_task(
            task_type=task_type,
            companies=[company],
        )

        final_answer = self._extract_final_text(task_type, result)
        validation = self._extract_validation(result)

        return {
            "task_type": task_type.value,
            "company": company,
            "companies": None,
            "comparison_focus": None,
            "final_answer": final_answer,
            "validation": validation,
        }

    def compare_companies(
        self,
        companies: list[str],
        comparison_focus: str = "general",
        question: str | None = None,
    ) -> dict:
        unique_companies = []
        for company in companies:
            if company not in unique_companies:
                unique_companies.append(company)

        if len(unique_companies) < 2:
            raise ValueError("At least two unique companies are required for comparison.")

        result = self.router.run_task(
            task_type=TaskType.COMPARISON_ANALYSIS,
            companies=unique_companies,
            comparison_focus=comparison_focus,
        )

        analysis_text = self._to_text(result.get("comparison", ""))

        user_question = question or (
            f"Compare {', '.join(unique_companies)} from a {comparison_focus} perspective."
        )

        composed_output = self.composer.compose(
            user_question=user_question,
            analysis_text=analysis_text,
        )

        final_answer = self._to_text(composed_output)

        return {
            "task_type": TaskType.COMPARISON_ANALYSIS.value,
            "company": None,
            "companies": unique_companies,
            "comparison_focus": comparison_focus,
            "final_answer": final_answer,
            "validation": result.get("validation"),
        }

    def system_status(self) -> dict:
        chroma_exists = CHROMA_PERSIST_DIR.exists()
        chroma_files = []

        if chroma_exists:
            chroma_files = sorted([p.name for p in CHROMA_PERSIST_DIR.iterdir()])

        upload_dir = PRIVATE_DATA_DIR / "user_uploads"
        uploaded_pdf_count = 0
        if upload_dir.exists():
            uploaded_pdf_count = len(list(upload_dir.glob("*.pdf")))

        return {
            "backend": "online",
            "chroma_exists": chroma_exists,
            "chroma_files": chroma_files,
            "supported_companies": SUPPORTED_COMPANIES,
            "supported_intents": [t.value for t in TaskType],
            "uploaded_pdf_count": uploaded_pdf_count,
        }

    def save_uploaded_pdf(self, filename: str, data: bytes) -> dict:
        upload_dir = PRIVATE_DATA_DIR / "user_uploads"
        upload_dir.mkdir(parents=True, exist_ok=True)

        save_path = upload_dir / filename
        save_path.write_bytes(data)

        return {
            "filename": filename,
            "saved_to": str(save_path),
            "message": "File uploaded successfully.",
        }

    def _extract_final_text(self, task_type: TaskType, result: dict) -> str:
        if not isinstance(result, dict):
            return self._to_text(result)

        if task_type in {TaskType.RISK_ANALYSIS, TaskType.FINANCIAL_ANALYSIS}:
            return self._to_text(result.get("analysis", ""))

        if task_type == TaskType.STRATEGY_BRIEF:
            strategy_block = result.get("strategy", {})
            if isinstance(strategy_block, dict):
                return self._to_text(strategy_block.get("strategy", ""))
            return self._to_text(strategy_block)

        if "comparison" in result:
            return self._to_text(result["comparison"])

        if "analysis" in result:
            return self._to_text(result["analysis"])

        return self._to_text(result)

    def _extract_validation(self, result: dict):
        if not isinstance(result, dict):
            return None

        if "validation" in result:
            return result.get("validation")

        if "strategy" in result and isinstance(result["strategy"], dict):
            return result["strategy"].get("validation")

        return None


@lru_cache(maxsize=1)
def get_agent_service() -> AgentService:
    return AgentService()