from __future__ import annotations

from collections.abc import Awaitable, Callable

import flet as ft

from stackwise_ai.config.settings import AppSettings
from stackwise_ai.dto.recommendation_dto import RecommendationRequest, RecommendationResponse
from stackwise_ai.ui.styles import (
    ACCENT_BLUE,
    ACCENT_CYAN,
    ACCENT_GREEN,
    ACCENT_PURPLE,
    ACCENT_RED,
    BORDER,
    SURFACE,
    SURFACE_ELEVATED,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
    accent_card,
    subtitle,
)
from stackwise_ai.utils.validators import parse_int


def _section(title: str, controls: list[ft.Control]) -> ft.Container:
    return ft.Container(
        content=ft.Column(
            [
                ft.Text(title, color=TEXT_PRIMARY, size=17, weight=ft.FontWeight.W_700),
                ft.Column(controls, spacing=12),
            ],
            spacing=10,
            horizontal_alignment=ft.CrossAxisAlignment.START,
        ),
        padding=18,
        border_radius=14,
        bgcolor=SURFACE_ELEVATED,
        border=ft.border.all(1, BORDER),
    )


def _row_two_col(left: ft.Control, right: ft.Control) -> ft.Row:
    return ft.Row(
        [
            ft.Container(content=left, expand=1),
            ft.Container(content=right, expand=1),
        ],
        spacing=18,
        vertical_alignment=ft.CrossAxisAlignment.START,
    )


def _styled_text_field(
    label: str,
    hint_text: str = "",
    multiline: bool = False,
    min_lines: int = 1,
    value: str = "",
    numbers_only: bool = False,
) -> ft.TextField:
    return ft.TextField(
        label=label,
        hint_text=hint_text,
        value=value,
        multiline=multiline,
        min_lines=min_lines,
        input_filter=ft.NumbersOnlyInputFilter() if numbers_only else None,
        bgcolor=SURFACE,
        color=TEXT_PRIMARY,
        border_radius=12,
        border_color=BORDER,
        focused_border_color=ACCENT_CYAN,
    )


def _styled_dropdown(label: str, options: list[str]) -> ft.Dropdown:
    return ft.Dropdown(
        label=label,
        options=[ft.dropdown.Option(option) for option in options],
        bgcolor=SURFACE,
        color=TEXT_PRIMARY,
        border_radius=12,
        border_color=BORDER,
        focused_border_color=ACCENT_CYAN,
        max_menu_height=240,
    )


def build_recommendation_view(
    on_submit: Callable[[RecommendationRequest], Awaitable[None]],
    loading: bool,
    result: RecommendationResponse | None,
    on_back_dashboard: Callable[[], None],
    settings: AppSettings,
) -> ft.Control:
    """Build a clean, responsive recommendation form layout."""
    project_type_options = [option.replace("_", " ").title() for option in settings.project_types]

    project_name = _styled_text_field("Project Name", "e.g., Inventory Management System")
    project_description = _styled_text_field(
        "Project Description",
        "Describe your system (web app, AI chatbot, mobile app, etc.)",
        multiline=True,
        min_lines=4,
    )

    project_type = _styled_dropdown(
        "Project Type",
        project_type_options,
    )
    platform_target = _styled_dropdown("Platform Target", list(settings.platform_targets))

    experience_level = _styled_dropdown("Experience Level", ["Junior", "Intermediate", "Senior"])
    team_size = _styled_text_field("Team Size", value="5", numbers_only=True)

    deadline_weeks = _styled_text_field("Deadline (weeks)", value="10", numbers_only=True)
    requirement_stability = _styled_dropdown("Requirement Stability", list(settings.requirement_stability_options))
    client_involvement = _styled_dropdown("Client/User Involvement", list(settings.client_involvement_options))

    performance_requirement = _styled_dropdown("Performance Requirement", list(settings.performance_options))
    scalability_needs = _styled_dropdown("Scalability Needs", list(settings.scalability_options))

    preferred_language = _styled_text_field("Preferred Language (optional)")
    preferred_framework = _styled_text_field("Preferred Framework (optional)")

    real_time = ft.Checkbox(label="Real-time system", fill_color=ACCENT_CYAN)
    ai_integration = ft.Checkbox(label="AI integration", fill_color=ACCENT_CYAN)
    database_heavy = ft.Checkbox(label="Database-heavy", fill_color=ACCENT_CYAN)
    authentication = ft.Checkbox(label="Authentication system", fill_color=ACCENT_CYAN)

    advanced_content = ft.Column(
        [
            _row_two_col(preferred_language, preferred_framework),
            ft.Row(
                [
                    ft.Container(content=real_time, expand=1),
                    ft.Container(content=ai_integration, expand=1),
                    ft.Container(content=database_heavy, expand=1),
                    ft.Container(content=authentication, expand=1),
                ],
                spacing=10,
                wrap=True,
            ),
        ],
        spacing=12,
        visible=False,
    )

    toggle_button = ft.TextButton(
        "Show Advanced Options",
        icon=ft.Icons.EXPAND_MORE,
        style=ft.ButtonStyle(color=ACCENT_CYAN),
    )

    def toggle_advanced(_: ft.ControlEvent) -> None:
        advanced_content.visible = not advanced_content.visible
        toggle_button.icon = ft.Icons.EXPAND_LESS if advanced_content.visible else ft.Icons.EXPAND_MORE
        toggle_button.text = "Hide Advanced Options" if advanced_content.visible else "Show Advanced Options"
        toggle_button.update()
        advanced_content.update()

    toggle_button.on_click = toggle_advanced

    error_message = ft.Text("", color=ACCENT_RED, size=12)

    async def submit_handler(_: ft.ControlEvent) -> None:
        error_message.value = ""
        if not project_name.value or not project_name.value.strip():
            error_message.value = "Project Name is required."
            error_message.update()
            return
        if not project_description.value or not project_description.value.strip():
            error_message.value = "Project Description is required."
            error_message.update()
            return
        if not project_type.value:
            error_message.value = "Project Type is required."
            error_message.update()
            return

        special_features: list[str] = []
        if real_time.value:
            special_features.append("Real-time system")
        if ai_integration.value:
            special_features.append("AI integration")
        if database_heavy.value:
            special_features.append("Database-heavy")
        if authentication.value:
            special_features.append("Authentication system")

        request = RecommendationRequest(
            project_name=(project_name.value or "").strip(),
            project_description=(project_description.value or "").strip(),
            project_type=(project_type.value or "Web API").lower().replace(" ", "_"),
            platform_target=platform_target.value or "Web",
            experience_level=(experience_level.value or "Intermediate").lower(),
            team_size=parse_int(team_size.value or "5", 5),
            deadline_weeks=parse_int(deadline_weeks.value or "10", 10),
            requirement_stability=requirement_stability.value or "Fixed",
            client_involvement=client_involvement.value or "Medium",
            performance_requirement=performance_requirement.value or "Medium",
            scalability_needs=scalability_needs.value or "Medium",
            preferred_language=(preferred_language.value or "").strip(),
            preferred_framework=(preferred_framework.value or "").strip(),
            special_features=special_features,
            experience=(experience_level.value or "Intermediate").lower(),
        )
        await on_submit(request)

    result_card = accent_card(
        ft.Column(
            [
                ft.Text("Recommendation Result", color=TEXT_PRIMARY, size=18, weight=ft.FontWeight.W_700),
                subtitle("Generated output appears here after submission."),
                ft.Divider(color=BORDER),
                _result_row("Language", result.language if result else "-", ACCENT_BLUE),
                _result_row("Framework", result.framework if result else "-", ACCENT_PURPLE),
                _result_row("SDLC Model", result.model if result else "-", ACCENT_CYAN),
                _result_row("Confidence", _get_confidence(result), ACCENT_GREEN),
                ft.Text(
                    result.explanation if result else "Submit the form to generate recommendations.",
                    color=TEXT_SECONDARY,
                    size=12,
                    selectable=True,
                ),
            ],
            spacing=10,
            horizontal_alignment=ft.CrossAxisAlignment.START,
        )
    )

    main_column = ft.ListView(
        [
            ft.Row(
                [
                    ft.Column(
                        [
                            ft.Text("Recommendation Engine", color=TEXT_PRIMARY, size=28, weight=ft.FontWeight.BOLD),
                            subtitle("Describe your project and get balanced language, framework, and SDLC suggestions."),
                        ],
                        spacing=6,
                    ),
                    ft.Container(expand=True),
                    ft.TextButton(
                        "Back to Dashboard",
                        on_click=lambda _: on_back_dashboard(),
                        style=ft.ButtonStyle(color=ACCENT_CYAN),
                    ),
                ],
                vertical_alignment=ft.CrossAxisAlignment.START,
            ),
            _section("Project Overview", [project_name, project_description]),
            _section("Project Details", [_row_two_col(project_type, platform_target)]),
            _section("Team & Experience", [_row_two_col(experience_level, team_size)]),
            _section(
                "Constraints",
                [
                    _row_two_col(deadline_weeks, requirement_stability),
                    ft.Container(content=client_involvement),
                ],
            ),
            _section("Technical Requirements", [_row_two_col(performance_requirement, scalability_needs)]),
            _section("Advanced Options", [toggle_button, advanced_content]),
            ft.Column(
                [
                    error_message,
                    ft.Row(
                        [
                            ft.ElevatedButton(
                                "Generate Recommendation",
                                icon=ft.Icons.PLAY_ARROW_ROUNDED,
                                on_click=submit_handler,
                                style=ft.ButtonStyle(
                                    bgcolor=ACCENT_BLUE,
                                    color="#08111f",
                                    shape=ft.RoundedRectangleBorder(radius=12),
                                    padding=ft.padding.symmetric(16, 20),
                                ),
                            ),
                            ft.Container(
                                visible=loading,
                                content=ft.Row(
                                    [
                                        ft.ProgressRing(color=ACCENT_CYAN, stroke_width=2),
                                        ft.Text("Generating recommendation...", color=TEXT_SECONDARY),
                                    ],
                                    spacing=10,
                                ),
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=14,
                    ),
                ],
                spacing=10,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            result_card,
        ],
        expand=True,
        spacing=22,
        padding=0,
    )

    return ft.Container(
        content=main_column,
        padding=ft.padding.all(18),
        expand=True,
    )


def _result_row(label: str, value: str, color: str) -> ft.Row:
    """Create a styled result row."""
    return ft.Row(
        [
            ft.Text(label, color=TEXT_SECONDARY, size=12, weight=ft.FontWeight.W_600),
            ft.Container(
                content=ft.Text(value, color="white", weight=ft.FontWeight.W_600, size=11),
                padding=ft.padding.symmetric(6, 10),
                border_radius=8,
                bgcolor=f"{color}22",
                border=ft.border.all(1, color),
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
    )


def _get_confidence(result: RecommendationResponse | None) -> str:
    """Calculate confidence percentage from result scores."""
    if not result or not result.scores:
        return "0%"
    top_score = max(result.scores.values())
    total = sum(result.scores.values()) or 1.0
    return f"{round((top_score / total) * 100, 1)}%"

