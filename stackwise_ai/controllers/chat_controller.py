from __future__ import annotations

from stackwise_ai.dto.chat_dto import ChatRequest, ChatResponse
from stackwise_ai.services.ollama_service import OllamaService
from stackwise_ai.utils.errors import ExternalServiceError


class ChatController:
    """Coordinates chatbot requests between UI and Ollama service."""

    def __init__(self, ollama_service: OllamaService) -> None:
        self._ollama_service = ollama_service

    def handle_chat(self, request: ChatRequest) -> ChatResponse:
        """Return a chat response and normalize external service failures."""
        message = (request.message or "").strip()
        if not message:
            return ChatResponse(answer="Please enter a message so I can help.")

        try:
            response = self._ollama_service.generate_explanation(message)
            return ChatResponse(answer=response)
        except ExternalServiceError:
            return ChatResponse(answer="Chatbot is currently unavailable. Ensure Ollama is running on your machine.")
