from __future__ import annotations

from typing import Any

from stackwise_ai.dto.recommendation_dto import RecommendationRequest


class ScoringService:
    """Applies deterministic scoring rules to language options."""

    def calculate_language_scores(
        self,
        request: RecommendationRequest,
        languages: list[dict[str, Any]],
    ) -> dict[str, float]:
        """Return score per language based on project profile constraints."""
        scores: dict[str, float] = {}
        for language in languages:
            name = str(language.get("name", "Unknown"))
            score = 0.0

            if request.normalized_project_type in language.get("project_types", []):
                score += 50.0
            if request.normalized_experience in language.get("experience", []):
                score += 25.0
            if request.deadline_weeks <= 8 and bool(language.get("rapid_dev")):
                score += 15.0

            if request.team_size >= 8 and name == "Java":
                score += 10.0
            if request.team_size <= 4 and name == "Python":
                score += 10.0

            scores[name] = round(score, 2)

        return scores
