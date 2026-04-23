from __future__ import annotations

from typing import Any

from stackwise_ai.dto.recommendation_dto import RecommendationRequest


class SDLCSelectionService:
    """Ranks SDLC models based on deadlines, team size, and project type."""

    def select(self, request: RecommendationRequest, sdlc_models: list[dict[str, Any]]) -> str:
        """Return the best SDLC model for the request profile."""
        deadline_type = "short" if request.deadline_weeks <= 8 else "flexible"
        team_size_band = self._team_size_band(request.team_size)

        ranked = sorted(
            sdlc_models,
            key=lambda item: self._score(item, request.normalized_project_type, deadline_type, team_size_band),
            reverse=True,
        )

        if not ranked:
            return "Agile"
        return str(ranked[0].get("name", "Agile"))

    def _score(
        self,
        model: dict[str, Any],
        project_type: str,
        deadline_type: str,
        team_size_band: str,
    ) -> int:
        score = 0
        if project_type in model.get("project_types", []):
            score += 3
        if deadline_type == model.get("deadline"):
            score += 2
        if team_size_band in model.get("team_sizes", []):
            score += 1
        return score

    def _team_size_band(self, team_size: int) -> str:
        if team_size <= 4:
            return "small"
        if team_size <= 8:
            return "medium"
        return "large"
