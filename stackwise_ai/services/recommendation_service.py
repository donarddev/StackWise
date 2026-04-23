from __future__ import annotations

from stackwise_ai.dto.recommendation_dto import RecommendationRequest, RecommendationResponse
from stackwise_ai.repositories.data_repository import DataRepository
from stackwise_ai.services.framework_selection_service import FrameworkSelectionService
from stackwise_ai.services.ollama_service import OllamaService
from stackwise_ai.services.scoring_service import ScoringService
from stackwise_ai.services.sdlc_selection_service import SDLCSelectionService
from stackwise_ai.utils.errors import DataAccessError, ExternalServiceError, ValidationError


class RecommendationService:
    """Orchestrates recommendation flow and composes the response DTO."""

    def __init__(
        self,
        repository: DataRepository,
        scoring_service: ScoringService,
        framework_selection_service: FrameworkSelectionService,
        sdlc_selection_service: SDLCSelectionService,
        ollama_service: OllamaService,
    ) -> None:
        self._repository = repository
        self._scoring_service = scoring_service
        self._framework_selection_service = framework_selection_service
        self._sdlc_selection_service = sdlc_selection_service
        self._ollama_service = ollama_service

    def recommend(self, request: RecommendationRequest) -> RecommendationResponse:
        """Generate recommendation output from request and static datasets."""
        self._validate_request(request)

        languages = self._repository.get_languages()
        frameworks = self._repository.get_frameworks()
        sdlc_models = self._repository.get_sdlc_models()

        scores = self._scoring_service.calculate_language_scores(request, languages)
        top_language = max(scores, key=scores.get) if scores else "Python"

        framework = self._framework_selection_service.select(top_language, frameworks, request)
        sdlc_model = self._sdlc_selection_service.select(request, sdlc_models)

        explanation_prompt = self._build_explanation_prompt(
            request,
            top_language,
            framework,
            sdlc_model,
            scores,
        )
        explanation = self._safe_generate_explanation(explanation_prompt)

        return RecommendationResponse(
            language=top_language,
            framework=framework,
            model=sdlc_model,
            explanation=explanation,
            scores=scores,
        )

    def _validate_request(self, request: RecommendationRequest) -> None:
        """Validate required request fields before processing."""
        if not request.project_name.strip():
            raise ValidationError("Project name is required.")
        if not request.project_description.strip():
            raise ValidationError("Project description is required.")
        if request.team_size <= 0:
            raise ValidationError("Team size must be greater than zero.")
        if request.deadline_weeks <= 0:
            raise ValidationError("Deadline must be greater than zero weeks.")

    def _safe_generate_explanation(self, prompt: str) -> str:
        """Generate explanation with graceful fallback when Ollama fails."""
        try:
            return self._ollama_service.generate_explanation(prompt)
        except ExternalServiceError:
            return "Recommendation generated, but explanation is unavailable because Ollama could not be reached."
        except DataAccessError:
            return "Recommendation generated without explanation due to incomplete supporting data."

    def _build_explanation_prompt(
        self,
        request: RecommendationRequest,
        language: str,
        framework: str,
        sdlc_model: str,
        scores: dict[str, float],
    ) -> str:
        """Build a comprehensive explanation prompt using all available request data."""
        
        # Format special features if provided
        special_features_str = ", ".join(request.special_features) if request.special_features else "None"
        
        # Build detailed context
        context_parts = [
            "You are StackWise AI, an expert recommendation engine.",
            "Explain the recommendation in concise, professional academic style.",
            "",
            "PROJECT PROFILE:",
            f"  Name: {request.project_name}",
            f"  Description: {request.project_description}",
            f"  Type: {request.normalized_project_type}",
            f"  Platform: {request.platform_target}",
            "",
            "TEAM & CONSTRAINTS:",
            f"  Experience Level: {request.normalized_experience}",
            f"  Team Size: {request.team_size}",
            f"  Deadline: {request.deadline_weeks} weeks",
            f"  Requirements: {request.requirement_stability}",
            f"  Client Involvement: {request.client_involvement}",
            "",
            "TECHNICAL CONTEXT:",
            f"  Performance Requirement: {request.performance_requirement}",
            f"  Scalability Needs: {request.scalability_needs}",
            f"  Special Features: {special_features_str}",
        ]
        
        # Add preferred technologies if specified
        if request.preferred_language or request.preferred_framework:
            context_parts.append("")
            context_parts.append("PREFERENCES:")
            if request.preferred_language:
                context_parts.append(f"  Preferred Language: {request.preferred_language}")
            if request.preferred_framework:
                context_parts.append(f"  Preferred Framework: {request.preferred_framework}")
        
        # Add recommendation
        context_parts.extend([
            "",
            "RECOMMENDATION:",
            f"  Language: {language}",
            f"  Framework: {framework}",
            f"  SDLC Model: {sdlc_model}",
            f"  Confidence Scores: {scores}",
            "",
            "Provide a concise explanation (2-3 sentences) of why this stack is ideal for this project.",
        ])
        
        return "\n".join(context_parts)
