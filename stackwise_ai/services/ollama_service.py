from __future__ import annotations

import json
from typing import Any
from urllib.error import URLError
from urllib.request import Request, urlopen

from stackwise_ai.utils.errors import ExternalServiceError


class OllamaService:
    """Gateway service for local Ollama text generation."""

    def __init__(self, ollama_url: str, model_name: str, timeout_seconds: int = 30) -> None:
        self._ollama_url = ollama_url
        self._model_name = model_name
        self._timeout_seconds = timeout_seconds

    def generate_explanation(self, prompt: str) -> str:
        """Generate text from Ollama for the provided prompt."""
        payload = {
            "model": self._model_name,
            "prompt": prompt,
            "stream": False,
        }
        body = json.dumps(payload).encode("utf-8")
        request = Request(
            self._ollama_url,
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with urlopen(request, timeout=self._timeout_seconds) as response:
                raw = response.read().decode("utf-8")
                parsed: dict[str, Any] = json.loads(raw)
                response_text = str(parsed.get("response", "")).strip()
                if not response_text:
                    raise ExternalServiceError("Ollama returned an empty response.")
                return response_text
        except (TimeoutError, URLError, json.JSONDecodeError, OSError) as error:
            raise ExternalServiceError("Could not connect to local Ollama service.") from error
