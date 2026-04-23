from __future__ import annotations

from collections.abc import Callable
from typing import Any

import flet as ft

from stackwise_ai.ui.styles import ACCENT_BLUE, ACCENT_CYAN, ACCENT_GREEN, ACCENT_PURPLE, ACCENT_RED, TEXT_PRIMARY, TEXT_SECONDARY, accent_card, glass_container, subtitle


def build_documentation_view(
    search_value: str,
    items: list[dict[str, Any]],
    selected_item: str,
    error_message: str,
    on_search_change: Callable[[ft.ControlEvent], None],
    on_select_item: Callable[[str], None],
    on_back_dashboard: Callable[[], None],
) -> ft.Control:
    """Build documentation explorer from repository-backed datasets."""
    filtered_items = [item for item in items if search_value.lower() in _item_name(item).lower()]
    detail = next((item for item in items if _item_name(item) == selected_item), None)

    card_grid = ft.ListView(expand=True, spacing=12, padding=6)
    for item in filtered_items:
        name = _item_name(item)
        accent = _item_accent(item)
        active = name == selected_item

        card_grid.controls.append(
            ft.GestureDetector(
                on_tap=lambda _, current_name=name: on_select_item(current_name),
                content=ft.Container(
                    padding=16,
                    border_radius=18,
                    bgcolor="#17233aff" if active else "#0f1728",
                    border=ft.border.all(1, accent if active else "#22304bcc"),
                    content=ft.Row(
                        [
                            ft.Container(width=12, height=12, border_radius=6, bgcolor=accent),
                            ft.Column(
                                [
                                    ft.Text(name, color=TEXT_PRIMARY, weight=ft.FontWeight.W_600),
                                    ft.Text(_item_description(item), color=TEXT_SECONDARY, size=12, max_lines=2, overflow=ft.TextOverflow.ELLIPSIS),
                                ],
                                spacing=4,
                                expand=True,
                            ),
                        ],
                        spacing=12,
                    ),
                ),
            )
        )

    details_panel = ft.Column(
        _build_details_panel(detail, selected_item),
        spacing=12,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    main_content = ft.Column(
        [
            ft.Row(
                [
                    ft.Column(
                        [
                            ft.Text("Documentation Explorer", color=TEXT_PRIMARY, size=24, weight=ft.FontWeight.BOLD),
                            subtitle("Browse stack options and inspect their strengths, weaknesses, and use cases."),
                        ],
                        spacing=6,
                    ),
                    ft.Container(expand=True),
                    ft.TextButton("Back to Dashboard", on_click=lambda _: on_back_dashboard(), style=ft.ButtonStyle(color=ACCENT_CYAN)),
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
            ft.TextField(
                value=search_value,
                hint_text="Search technologies...",
                border_radius=14,
                bgcolor="#0f1728",
                color=TEXT_PRIMARY,
                prefix_icon=ft.Icons.SEARCH,
                on_change=on_search_change,
            ),
            ft.Text(error_message, color=ACCENT_RED, size=12, visible=bool(error_message)),
            ft.Row(
                [
                    ft.Container(
                        expand=1,
                        content=accent_card(
                            ft.Column(
                                [
                                    ft.Text("Technologies", color=TEXT_PRIMARY, size=18, weight=ft.FontWeight.W_600),
                                    card_grid,
                                ],
                                spacing=12,
                                expand=True,
                            )
                        ),
                    ),
                    ft.Container(
                        expand=1,
                        content=accent_card(details_panel),
                    ),
                ],
                spacing=16,
                vertical_alignment=ft.CrossAxisAlignment.START,
                expand=True,
            ),
        ],
        spacing=16,
        expand=True,
    )

    return glass_container(
        main_content,
        padding=22,
    )


def _detail_block(title: str, values: list[str]) -> ft.Control:
    return ft.Column(
        [
            ft.Text(title, color=TEXT_PRIMARY, weight=ft.FontWeight.W_600),
            ft.Column([ft.Text(f"• {value}", color=TEXT_SECONDARY) for value in values], spacing=4),
        ],
        spacing=6,
    )


def _item_name(item: dict[str, Any]) -> str:
    return str(item.get("name", "Unknown"))


def _item_description(item: dict[str, Any]) -> str:
    if "language" in item:
        return f"Framework for {item.get('language', 'Unknown')} projects."
    if "deadline" in item:
        return f"SDLC model optimized for {item.get('deadline', 'mixed')} deadlines."
    return "Programming language option in StackWise recommendation datasets."


def _item_accent(item: dict[str, Any]) -> str:
    if "language" in item:
        return ACCENT_CYAN
    if "deadline" in item:
        return ACCENT_GREEN
    if item.get("name") == "Java":
        return ACCENT_PURPLE
    return ACCENT_BLUE


def _build_details_panel(item: dict[str, Any] | None, selected_item: str) -> list[ft.Control]:
    if item is None:
        return [
            ft.Text(selected_item, color=TEXT_PRIMARY, size=20, weight=ft.FontWeight.W_600),
            ft.Text("Select an item to view detailed metadata.", color=TEXT_SECONDARY),
        ]

    project_types = [str(value) for value in item.get("project_types", [])]
    experience = [str(value) for value in item.get("experience", [])]
    team_sizes = [str(value) for value in item.get("team_sizes", [])]

    blocks: list[ft.Control] = [
        ft.Text(_item_name(item), color=TEXT_PRIMARY, size=20, weight=ft.FontWeight.W_600),
        ft.Text(_item_description(item), color=TEXT_SECONDARY),
        ft.Divider(color="#22304bcc"),
    ]

    if project_types:
        blocks.append(_detail_block("Project types", project_types))
    if experience:
        blocks.append(_detail_block("Experience compatibility", experience))
    if team_sizes:
        blocks.append(_detail_block("Team size bands", team_sizes))
    if "rapid_dev" in item:
        blocks.append(_detail_block("Rapid development", ["Yes" if item.get("rapid_dev") else "No"]))
    if "deadline" in item:
        blocks.append(_detail_block("Preferred deadline", [str(item.get("deadline"))]))

    return blocks
