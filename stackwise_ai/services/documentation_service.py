from __future__ import annotations

from typing import Any

from stackwise_ai.repositories.data_repository import DataRepository


class DocumentationService:
    """Facade that loads static documentation datasets."""

    def __init__(self, repository: DataRepository) -> None:
        self._repository = repository

    def load_all(self) -> dict[str, list[dict[str, Any]]]:
        """Load every static dataset needed by the documentation explorer."""
        return {
            "languages": self._repository.get_languages(),
            "frameworks": self._repository.get_frameworks(),
            "sdlc_models": self._repository.get_sdlc_models(),
        }
