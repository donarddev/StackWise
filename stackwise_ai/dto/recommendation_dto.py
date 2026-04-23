from __future__ import annotations

from dataclasses import dataclass, field


PROJECT_TYPE_ALIASES: dict[str, str] = {
    "web application": "web_api",
    "api / backend system": "web_api",
    "api/backend system": "web_api",
    "ai / machine learning": "ml_backend",
    "ai/machine learning": "ml_backend",
    "game development": "prototype",
    "desktop app": "prototype",
    "mobile app": "prototype",
}

EXPERIENCE_ALIASES: dict[str, str] = {
    "beginner": "junior",
    "intermediate": "intermediate",
    "advanced": "senior",
    "junior": "junior",
    "senior": "senior",
}


@dataclass(frozen=True)
class RecommendationRequest:
    """Input DTO carrying project constraints and preferences for recommendations."""

    # Project Overview
    project_name: str
    project_description: str
    
    # Project Details
    project_type: str
    platform_target: str
    
    # Team & Experience
    experience_level: str
    team_size: int
    
    # Project Constraints
    deadline_weeks: int
    requirement_stability: str
    client_involvement: str
    
    # Technical Requirements
    performance_requirement: str
    scalability_needs: str
    
    # Advanced Options (optional)
    preferred_language: str = ""
    preferred_framework: str = ""
    special_features: list[str] = field(default_factory=list)
    
    # Legacy support (for backward compatibility)
    experience: str = ""

    @property
    def normalized_project_type(self) -> str:
        """Return a dataset-compatible project type value."""
        raw_value = (self.project_type or "").strip().lower()
        if raw_value in PROJECT_TYPE_ALIASES:
            return PROJECT_TYPE_ALIASES[raw_value]
        return raw_value if raw_value else "web_api"

    @property
    def normalized_experience(self) -> str:
        """Return a dataset-compatible experience level."""
        source_value = self.experience or self.experience_level
        raw_value = (source_value or "").strip().lower()
        if raw_value in EXPERIENCE_ALIASES:
            return EXPERIENCE_ALIASES[raw_value]
        return "intermediate"


@dataclass(frozen=True)
class RecommendationResponse:
    """Output DTO for recommendation results and confidence scores."""

    language: str
    framework: str
    model: str
    explanation: str
    scores: dict[str, float]
