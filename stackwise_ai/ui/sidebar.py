from __future__ import annotations

from collections.abc import Callable

import flet as ft

from stackwise_ai.ui.styles import ACCENT_BLUE, ACCENT_CYAN, ACCENT_PURPLE, BORDER, SURFACE_ELEVATED, TEXT_PRIMARY, TEXT_SECONDARY, glass_container


def build_sidebar(active_view: str, on_navigate: Callable[[str], None]) -> ft.Container:
    """Build left navigation sidebar for all app views."""
    nav_items = [
        ("dashboard", "Dashboard", ft.Icons.DASHBOARD_OUTLINED, ACCENT_BLUE),
        ("chat", "Chatbot", ft.Icons.SMART_TOY_OUTLINED, ACCENT_PURPLE),
        ("recommendations", "Recommendations", ft.Icons.TIPS_AND_UPDATES_OUTLINED, ACCENT_CYAN),
        ("documentation", "Documentation", ft.Icons.LIBRARY_BOOKS_OUTLINED, "#34d399"),
    ]

    def build_item(route: str, label: str, icon: str, accent: str) -> ft.GestureDetector:
        hovered = {"value": False}

        icon_box = ft.Container(
            width=40,
            height=40,
            border_radius=14,
            alignment=ft.alignment.Alignment(0, 0),
            bgcolor=accent if active_view == route else "#111b2fcc",
            content=ft.Icon(icon, color="#08111f" if active_view == route else accent, size=20),
        )

        label_text = ft.Text(
            label,
            color=TEXT_PRIMARY if active_view == route else TEXT_SECONDARY,
            weight=ft.FontWeight.W_600,
        )

        row = ft.Row([icon_box, label_text], spacing=14, alignment=ft.MainAxisAlignment.START)
        tile = ft.Container(
            content=row,
            padding=14,
            border_radius=18,
            bgcolor="#111b2f" if active_view == route else "transparent",
            border=ft.border.all(1, BORDER if active_view == route else "transparent"),
        )

        def refresh() -> None:
            tile.bgcolor = "#15233ccc" if hovered["value"] and active_view != route else ("#111b2f" if active_view == route else "transparent")
            tile.border = ft.border.all(1, BORDER if active_view == route or hovered["value"] else "transparent")
            icon_box.bgcolor = accent if active_view == route or hovered["value"] else "#111b2fcc"
            icon_box.content = ft.Icon(icon, color="#08111f" if active_view == route or hovered["value"] else accent, size=20)
            label_text.color = TEXT_PRIMARY if active_view == route or hovered["value"] else TEXT_SECONDARY
            tile.update()

        def handle_hover(event: ft.HoverEvent) -> None:
            hovered["value"] = event.data == "true"
            refresh()

        def handle_tap(_: ft.TapEvent) -> None:
            on_navigate(route)

        return ft.GestureDetector(content=tile, on_tap=handle_tap, on_hover=handle_hover)

    return glass_container(
        ft.Column(
            [
                ft.Row(
                    [
                        ft.Container(
                            width=46,
                            height=46,
                            border_radius=16,
                            alignment=ft.alignment.Alignment(0, 0),
                            gradient=ft.LinearGradient(colors=[ACCENT_BLUE, ACCENT_PURPLE]),
                            content=ft.Icon(ft.Icons.AUTO_GRAPH, color="#08111f"),
                        ),
                        ft.Column(
                            [
                                ft.Text("StackWise AI", color=TEXT_PRIMARY, size=20, weight=ft.FontWeight.BOLD),
                                ft.Text("Decision support cockpit", color=TEXT_SECONDARY, size=11),
                            ],
                            spacing=2,
                            tight=True,
                        ),
                    ],
                    spacing=12,
                    alignment=ft.MainAxisAlignment.START,
                ),
                ft.Container(height=1, bgcolor=BORDER, margin=ft.margin.only(top=12, bottom=16)),
                ft.Column(
                    [build_item(route, label, icon, accent) for route, label, icon, accent in nav_items],
                    spacing=8,
                ),
                ft.Container(expand=True),
                ft.Container(
                    padding=14,
                    border_radius=18,
                    bgcolor=SURFACE_ELEVATED,
                    border=ft.border.all(1, BORDER),
                    content=ft.Column(
                        [
                            ft.Text("Local AI mode", color=TEXT_PRIMARY, weight=ft.FontWeight.W_600),
                            ft.Text("Ollama only", color=TEXT_SECONDARY, size=12),
                        ],
                        spacing=4,
                    ),
                ),
            ],
            spacing=0,
            expand=True,
        ),
        padding=20,
    )
