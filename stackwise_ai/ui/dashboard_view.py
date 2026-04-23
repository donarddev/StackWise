from __future__ import annotations

from collections.abc import Callable

import flet as ft

from stackwise_ai.ui.styles import ACCENT_BLUE, ACCENT_CYAN, ACCENT_PURPLE, TEXT_PRIMARY, TEXT_SECONDARY, accent_card, glass_container, subtitle


def build_dashboard_view(on_start_recommendation: Callable[[], None], on_open_chatbot: Callable[[], None]) -> ft.Control:
    """Build dashboard landing view with action shortcuts."""
    hero = ft.Column(
        [
            ft.Text("Welcome to StackWise AI", size=32, weight=ft.FontWeight.BOLD, color=TEXT_PRIMARY),
            ft.Text(
                "An AI-powered decision cockpit for selecting languages, frameworks, and SDLC models with local Ollama explanations.",
                size=14,
                color=TEXT_SECONDARY,
            ),
            ft.Row(
                [
                    ft.ElevatedButton(
                        "Start Recommendation",
                        icon=ft.Icons.AUTO_AWESOME,
                        style=ft.ButtonStyle(
                            bgcolor=ACCENT_BLUE,
                            color="#08111f",
                            shape=ft.RoundedRectangleBorder(radius=14),
                        ),
                        on_click=lambda _: on_start_recommendation(),
                    ),
                    ft.ElevatedButton(
                        "Open Chatbot",
                        icon=ft.Icons.CHAT_BUBBLE_OUTLINE,
                        style=ft.ButtonStyle(
                            bgcolor=ACCENT_PURPLE,
                            color="#08111f",
                            shape=ft.RoundedRectangleBorder(radius=14),
                        ),
                        on_click=lambda _: on_open_chatbot(),
                    ),
                ],
                spacing=14,
            ),
        ],
        spacing=16,
        tight=True,
    )

    cards = ft.Row(
        [
            accent_card(
                ft.Column(
                    [ft.Icon(ft.Icons.LANGUAGE, color=ACCENT_CYAN, size=28), ft.Text("Language intelligence", color=TEXT_PRIMARY), subtitle("Ranked recommendations for Python, Java, and more.")],
                    spacing=10,
                )
            ),
            accent_card(
                ft.Column(
                    [ft.Icon(ft.Icons.LAYERS_OUTLINED, color=ACCENT_BLUE, size=28), ft.Text("Framework guidance", color=TEXT_PRIMARY), subtitle("Aligns backend stack choices with project constraints.")],
                    spacing=10,
                )
            ),
            accent_card(
                ft.Column(
                    [ft.Icon(ft.Icons.FACT_CHECK_OUTLINED, color=ACCENT_PURPLE, size=28), ft.Text("SDLC strategy", color=TEXT_PRIMARY), subtitle("Selects delivery models that fit team size and deadlines.")],
                    spacing=10,
                )
            ),
        ],
        spacing=16,
        wrap=True,
    )

    return glass_container(
        ft.Column(
            [
                hero,
                ft.Container(height=10),
                ft.Row(
                    [
                        ft.Container(
                            expand=2,
                            content=glass_container(
                                ft.Column(
                                    [
                                        ft.Text("System snapshot", color=TEXT_PRIMARY, size=18, weight=ft.FontWeight.W_600),
                                        subtitle("Futuristic interface, local AI, layered architecture, and data-driven recommendations."),
                                    ],
                                    spacing=10,
                                )
                            ),
                        ),
                        ft.Container(
                            expand=1,
                            content=glass_container(
                                ft.Column(
                                    [
                                        ft.Text("Quick access", color=TEXT_PRIMARY, size=18, weight=ft.FontWeight.W_600),
                                        subtitle("Move directly into recommendation or chatbot workflows."),
                                    ],
                                    spacing=10,
                                )
                            ),
                        ),
                    ],
                    spacing=16,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                ),
                cards,
            ],
            spacing=18,
        ),
        padding=22,
    )
