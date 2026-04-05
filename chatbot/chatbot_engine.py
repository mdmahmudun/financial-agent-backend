from tasks.task_router import TaskRouter
from agents.intent_classifier_agent import IntentClassifierAgent
from agents.final_answer_composer import FinalAnswerComposerAgent


class ChatbotEngine:
    """
    Task-driven chatbot with LLM-based intent classification
    and LLM-based final answer composition.
    """

    def __init__(self):
        self.intent_classifier = IntentClassifierAgent()
        self.task_router = TaskRouter()
        self.composer = FinalAnswerComposerAgent()

    def _to_text(self, value) -> str:
        """
        Normalize CrewAI / dict / plain text outputs into a string.
        """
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

    def _extract_analysis_text(self, result: dict) -> str:
        if not isinstance(result, dict):
            return self._to_text(result)

        if "comparison" in result:
            return self._to_text(result["comparison"])

        if "analysis" in result:
            return self._to_text(result["analysis"])

        if "strategy" in result and isinstance(result["strategy"], dict):
            if "strategy" in result["strategy"]:
                return self._to_text(result["strategy"]["strategy"])

        return self._to_text(result)

    def _extract_validation(self, result: dict):
        if not isinstance(result, dict):
            return None

        if "validation" in result:
            return result.get("validation")

        if "strategy" in result and isinstance(result["strategy"], dict):
            return result["strategy"].get("validation")

        return None

    def handle_message(self, user_input: str, verbose: bool = True):
        classification = self.intent_classifier.classify(user_input)

        task_type = classification["intent"]
        companies = classification["companies"]
        comparison_focus = classification.get("comparison_focus")

        result = self.task_router.run_task(
            task_type=task_type,
            companies=companies,
            comparison_focus=comparison_focus,
        )

        analysis_text = self._extract_analysis_text(result)
        validation = self._extract_validation(result)

        composed_output = self.composer.compose(
            user_question=user_input,
            analysis_text=analysis_text,
        )

        final_answer = self._to_text(composed_output)

        return {
            "final_answer": final_answer,
            "details": analysis_text if verbose else None,
            "validation": validation,
            "classification": classification,
        }