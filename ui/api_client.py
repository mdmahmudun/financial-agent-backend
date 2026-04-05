import os
import requests
import streamlit as st


DEFAULT_API_BASE_URL = "http://localhost:8000"


class APIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def health(self) -> dict:
        response = requests.get(f"{self.base_url}/health", timeout=30)
        return self._handle_response(response)

    def system_status(self) -> dict:
        response = requests.get(f"{self.base_url}/system/status", timeout=60)
        return self._handle_response(response)

    def chat(self, message: str) -> dict:
        response = requests.post(
            f"{self.base_url}/chat",
            json={"message": message},
            timeout=300,
        )
        return self._handle_response(response)

    def risk_analysis(self, company: str) -> dict:
        response = requests.post(
            f"{self.base_url}/analysis/risk",
            json={"company": company},
            timeout=300,
        )
        return self._handle_response(response)

    def financial_analysis(self, company: str) -> dict:
        response = requests.post(
            f"{self.base_url}/analysis/financial",
            json={"company": company},
            timeout=300,
        )
        return self._handle_response(response)

    def strategy_brief(self, company: str) -> dict:
        response = requests.post(
            f"{self.base_url}/analysis/strategy",
            json={"company": company},
            timeout=300,
        )
        return self._handle_response(response)

    def compare_companies(
        self,
        companies: list[str],
        comparison_focus: str = "general",
        question: str | None = None,
    ) -> dict:
        payload = {
            "companies": companies,
            "comparison_focus": comparison_focus,
            "question": question,
        }

        response = requests.post(
            f"{self.base_url}/analysis/compare",
            json=payload,
            timeout=300,
        )
        return self._handle_response(response)

    def upload_pdf(self, uploaded_file) -> dict:
        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                uploaded_file.type or "application/pdf",
            )
        }

        response = requests.post(
            f"{self.base_url}/files/upload",
            files=files,
            timeout=300,
        )
        return self._handle_response(response)

    @staticmethod
    def _handle_response(response: requests.Response) -> dict:
        if response.ok:
            return response.json()

        try:
            detail = response.json().get("detail", response.text)
        except Exception:
            detail = response.text

        raise RuntimeError(detail)


def get_api_base_url() -> str:
    env_url = os.getenv("API_BASE_URL")
    if env_url:
        return env_url

    try:
        if "API_BASE_URL" in st.secrets:
            return st.secrets["API_BASE_URL"]
    except Exception:
        pass

    return DEFAULT_API_BASE_URL


def get_api_client() -> APIClient:
    return APIClient(get_api_base_url())