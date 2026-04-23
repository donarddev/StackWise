from __future__ import annotations

import flet as ft

from stackwise_ai.config.settings import AppSettings
from stackwise_ai.controllers.chat_controller import ChatController
from stackwise_ai.controllers.recommendation_controller import RecommendationController
from stackwise_ai.repositories.data_repository import DataRepository
from stackwise_ai.services.framework_selection_service import FrameworkSelectionService
from stackwise_ai.services.documentation_service import DocumentationService
from stackwise_ai.services.ollama_service import OllamaService
from stackwise_ai.services.recommendation_service import RecommendationService
from stackwise_ai.services.scoring_service import ScoringService
from stackwise_ai.services.sdlc_selection_service import SDLCSelectionService
from stackwise_ai.ui.app_shell import build_app_shell


def create_app() -> None:
    """Compose dependencies and launch the Flet application."""
    settings = AppSettings()

    repository = DataRepository(settings.data_dir)
    scoring_service = ScoringService()
    framework_service = FrameworkSelectionService()
    sdlc_service = SDLCSelectionService()
    ollama_service = OllamaService(
        settings.ollama_url,
        settings.ollama_model,
        settings.ollama_timeout_seconds,
    )
    chat_controller = ChatController(ollama_service)
    documentation_service = DocumentationService(repository)

    recommendation_service = RecommendationService(
        repository=repository,
        scoring_service=scoring_service,
        framework_selection_service=framework_service,
        sdlc_selection_service=sdlc_service,
        ollama_service=ollama_service,
    )
    recommendation_controller = RecommendationController(recommendation_service)

    def app(page: ft.Page) -> None:
        build_app_shell(page, recommendation_controller, chat_controller, documentation_service, settings)

    ft.app(target=app)
