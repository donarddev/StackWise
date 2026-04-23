from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppSettings:
    """Application configuration values used across the project."""

    ollama_url: str = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
    ollama_model: str = os.getenv("OLLAMA_MODEL", "llama3.2")
    ollama_timeout_seconds: int = int(os.getenv("OLLAMA_TIMEOUT_SECONDS", "30"))

    project_types: tuple[str, ...] = (
        "prototype",
        "web_api",
        "ml_backend",
        "enterprise",
    )
    platform_targets: tuple[str, ...] = ("Web", "Mobile", "Desktop", "Cross-platform")
    experience_levels: tuple[str, ...] = ("junior", "intermediate", "senior")
    requirement_stability_options: tuple[str, ...] = ("Fixed", "Likely to change")
    client_involvement_options: tuple[str, ...] = ("Low", "Medium", "High")
    performance_options: tuple[str, ...] = ("Low", "Medium", "High")
    scalability_options: tuple[str, ...] = ("Small", "Medium", "Large-scale")

    @property
    def project_root(self) -> Path:
        return Path(__file__).resolve().parents[2]

    @property
    def data_dir(self) -> Path:
        return self.project_root / "stackwise_ai" / "data"
