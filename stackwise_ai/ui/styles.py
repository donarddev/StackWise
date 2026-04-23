from __future__ import annotations

import flet as ft


PAGE_BG = "#050816"
SURFACE = "#0b1220cc"
SURFACE_ELEVATED = "#101a2ed9"
TEXT_PRIMARY = "#e8f1ff"
TEXT_SECONDARY = "#9bb0d1"
ACCENT_BLUE = "#4cc9f0"
ACCENT_PURPLE = "#8b5cf6"
ACCENT_CYAN = "#22d3ee"
ACCENT_GREEN = "#34d399"
ACCENT_RED = "#fb7185"
BORDER = "#23304bcc"


def glass_container(content: ft.Control, padding: int = 18, radius: int = 24) -> ft.Container:
    return ft.Container(
        content=content,
        padding=padding,
        border_radius=radius,
        bgcolor=SURFACE,
        border=ft.border.all(1, BORDER),
        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=24,
            color="#00000066",
            offset=ft.Offset(0, 10),
        ),
    )


def accent_card(content: ft.Control, padding: int = 18) -> ft.Container:
    return ft.Container(
        content=content,
        padding=padding,
        border_radius=24,
        bgcolor=SURFACE_ELEVATED,
        border=ft.border.all(1, "#2f436fcc"),
        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=32,
            color="#4cc9f01f",
            offset=ft.Offset(0, 12),
        ),
    )


def subtitle(text: str) -> ft.Text:
    return ft.Text(text, color=TEXT_SECONDARY, size=13)
