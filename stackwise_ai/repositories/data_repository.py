from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from stackwise_ai.utils.errors import DataAccessError


class DataRepository:
    """Repository that abstracts reads from static JSON datasets."""

    def __init__(self, data_directory: Path) -> None:
        self._data_directory = data_directory
        if not self._data_directory.exists() or not self._data_directory.is_dir():
            raise DataAccessError("Application data directory is missing or invalid.")

    def get_languages(self) -> list[dict[str, Any]]:
        return self._read_json("languages.json")

    def get_frameworks(self) -> list[dict[str, Any]]:
        return self._read_json("frameworks.json")

    def get_sdlc_models(self) -> list[dict[str, Any]]:
        return self._read_json("sdlc_models.json")

    def _read_json(self, file_name: str) -> list[dict[str, Any]]:
        path = self._data_directory / file_name
        if not path.exists() or not path.is_file():
            raise DataAccessError(f"Required data file was not found: {file_name}")

        try:
            with path.open("r", encoding="utf-8") as file:
                parsed: Any = json.load(file)
        except (OSError, json.JSONDecodeError) as error:
            raise DataAccessError(f"Failed to load dataset from {file_name}.") from error

        if not isinstance(parsed, list):
            raise DataAccessError(f"Invalid dataset format in {file_name}; expected a list.")

        validated_rows: list[dict[str, Any]] = []
        for item in parsed:
            if isinstance(item, dict):
                validated_rows.append(item)

        if not validated_rows:
            raise DataAccessError(f"Dataset is empty or invalid in {file_name}.")

        return validated_rows
