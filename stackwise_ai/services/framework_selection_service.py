from __future__ import annotations

from typing import Any

from stackwise_ai.dto.recommendation_dto import RecommendationRequest


class FrameworkSelectionService:
    """Selects a framework using language match and project constraints."""

    def select(
        self,
        language: str,
        frameworks: list[dict[str, Any]],
        request: RecommendationRequest,
    ) -> str:
        """Return the highest-ranked framework for a given language."""
        candidates = [item for item in frameworks if item.get("language") == language]
        if not candidates:
            return "No direct match"

        ranked = sorted(candidates, key=lambda item: self._score(item, request), reverse=True)
        return ranked[0]["name"]

    def _score(self, framework: dict[str, Any], request: RecommendationRequest) -> int:
        score = 0
        if request.normalized_project_type in framework.get("project_types", []):
            score += 3
        if request.normalized_experience in framework.get("experience", []):
            score += 2
        if request.deadline_weeks <= 8 and framework.get("rapid_dev"):
            score += 1
        return score
