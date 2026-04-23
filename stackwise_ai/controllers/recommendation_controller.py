from __future__ import annotations

from stackwise_ai.dto.recommendation_dto import RecommendationRequest, RecommendationResponse
from stackwise_ai.services.recommendation_service import RecommendationService
from stackwise_ai.utils.errors import DataAccessError, ValidationError


class RecommendationController:
    """Coordinates recommendation requests between UI and service layer."""

    def __init__(self, recommendation_service: RecommendationService) -> None:
        self._recommendation_service = recommendation_service

    def handle_recommendation(self, request: RecommendationRequest) -> RecommendationResponse:
        """Handle recommendation generation with user-friendly failures."""
        try:
            return self._recommendation_service.recommend(request)
        except ValidationError as error:
            return RecommendationResponse(
                language="-",
                framework="-",
                model="-",
                explanation=str(error),
                scores={},
            )
        except DataAccessError:
            return RecommendationResponse(
                language="-",
                framework="-",
                model="-",
                explanation="Recommendation data is unavailable. Please verify JSON files under stackwise_ai/data.",
                scores={},
            )
