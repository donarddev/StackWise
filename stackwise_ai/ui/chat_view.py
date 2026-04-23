from __future__ import annotations

from collections.abc import Awaitable, Callable

import flet as ft

from stackwise_ai.dto.chat_dto import ChatRequest
from stackwise_ai.ui.styles import ACCENT_BLUE, ACCENT_PURPLE, ACCENT_CYAN, ACCENT_RED, TEXT_PRIMARY, TEXT_SECONDARY, glass_container, subtitle


def build_chat_view(
    messages: list[dict[str, str]],
    message_value: str,
    typing: bool,
    error_message: str,
    on_send: Callable[[ChatRequest], Awaitable[None]],
    on_message_change: Callable[[ft.ControlEvent], None],
    on_back_dashboard: Callable[[], None],
) -> ft.Control:
    """Build chatbot view with conversation history and prompt input."""
    message_list = ft.ListView(expand=True, spacing=12, auto_scroll=True, padding=12)

    for item in messages:
        is_user = item["role"] == "user"
        message_list.controls.append(
            ft.Row(
                [
                    ft.Container(expand=1) if is_user else ft.Container(width=0),
                    ft.Container(
                        width=520,
                        content=ft.Container(
                            padding=16,
                            border_radius=18,
                            bgcolor="#17233aff" if is_user else "#0f1728",
                            border=ft.border.all(1, "#29405fcc"),
                            content=ft.Column(
                                [
                                    ft.Text(item["sender"], color=ACCENT_CYAN if is_user else ACCENT_PURPLE, size=11, weight=ft.FontWeight.W_600),
                                    ft.Text(item["text"], color=TEXT_PRIMARY, selectable=True),
                                ],
                                spacing=6,
                                tight=True,
                            ),
                        ),
                    ),
                    ft.Container(expand=1) if not is_user else ft.Container(width=0),
                ],
                alignment=ft.MainAxisAlignment.END if is_user else ft.MainAxisAlignment.START,
            )
        )

    async def send(_: ft.ControlEvent) -> None:
        await on_send(ChatRequest(message=message_value))

    return glass_container(
        ft.Column(
            [
                ft.Row(
                    [
                        ft.Column([ft.Text("AI Chatbot", color=TEXT_PRIMARY, size=24, weight=ft.FontWeight.BOLD), subtitle("Ask for rationale, tradeoffs, or architecture explanations powered by Ollama.")], spacing=6),
                        ft.Container(expand=True),
                        ft.TextButton("Back to Dashboard", on_click=lambda _: on_back_dashboard(), style=ft.ButtonStyle(color=ACCENT_CYAN)),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Container(
                    height=480,
                    border_radius=24,
                    bgcolor="#08101c",
                    border=ft.border.all(1, "#22304bcc"),
                    padding=10,
                    content=message_list,
                ),
                ft.Container(
                    visible=typing,
                    content=ft.Row(
                        [ft.ProgressRing(color=ACCENT_BLUE, stroke_width=2), ft.Text("StackWise AI is typing...", color=TEXT_SECONDARY)],
                        spacing=12,
                    ),
                ),
                ft.Text(error_message, color=ACCENT_RED, size=12, visible=bool(error_message)),
                ft.Row(
                    [
                        ft.TextField(
                            value=message_value,
                            hint_text="Type a question about languages, frameworks, or SDLC...",
                            expand=True,
                            border_radius=14,
                            bgcolor="#0f1728",
                            color=TEXT_PRIMARY,
                            on_change=on_message_change,
                        ),
                        ft.ElevatedButton(
                            "Send",
                            icon=ft.Icons.SEND_ROUNDED,
                            on_click=send,
                            style=ft.ButtonStyle(
                                bgcolor=ACCENT_PURPLE,
                                color="#08111f",
                                shape=ft.RoundedRectangleBorder(radius=14),
                            ),
                        ),
                    ],
                    spacing=12,
                ),
            ],
            spacing=16,
        ),
        padding=22,
    )
