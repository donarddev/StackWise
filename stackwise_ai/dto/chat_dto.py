from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ChatRequest:
    message: str


@dataclass(frozen=True)
class ChatResponse:
    answer: str
