from __future__ import annotations

import asyncio

import flet as ft

from stackwise_ai.config.settings import AppSettings
from stackwise_ai.controllers.chat_controller import ChatController
from stackwise_ai.controllers.recommendation_controller import RecommendationController
from stackwise_ai.dto.chat_dto import ChatRequest
from stackwise_ai.dto.recommendation_dto import RecommendationRequest, RecommendationResponse
from stackwise_ai.services.documentation_service import DocumentationService
from stackwise_ai.ui.chat_view import build_chat_view
from stackwise_ai.ui.dashboard_view import build_dashboard_view
from stackwise_ai.ui.documentation_view import build_documentation_view
from stackwise_ai.ui.recommendation_view import build_recommendation_view
from stackwise_ai.ui.sidebar import build_sidebar
from stackwise_ai.ui.styles import PAGE_BG
from stackwise_ai.utils.errors import DataAccessError


class StackWiseAppShell:
    """Main UI composition root that routes between app views."""

    def __init__(
        self,
        page: ft.Page,
        recommendation_controller: RecommendationController,
        chat_controller: ChatController,
        documentation_service: DocumentationService,
        settings: AppSettings,
    ) -> None:
        self.page = page
        self.recommendation_controller = recommendation_controller
        self.chat_controller = chat_controller
        self.documentation_service = documentation_service
        self.settings = settings

        self.active_view = "dashboard"
        self.recommendation_loading = False
        self.recommendation_result: RecommendationResponse | None = None
        self.chat_input = ""
        self.chat_typing = False
        self.chat_messages: list[dict[str, str]] = [
            {"role": "assistant", "sender": "StackWise AI", "text": "Describe your project and I will explain the best stack options."},
        ]
        self.chat_error = ""
        self.doc_search = ""
        self.doc_error = ""

        try:
            all_docs = self.documentation_service.load_all()
            self.doc_items = list(all_docs["languages"]) + list(all_docs["frameworks"]) + list(all_docs["sdlc_models"])
        except DataAccessError:
            self.doc_items = []
            self.doc_error = "Documentation data could not be loaded from stackwise_ai/data."
        self.doc_names = [item["name"] for item in self.doc_items]
        self.selected_doc_item = self.doc_names[0] if self.doc_names else "Python"

        self.content_host = ft.Container(expand=True, animate_opacity=250)
        self.sidebar_container = ft.Container(width=300)  # Will be populated in mount()

    def mount(self) -> None:
        """Apply page-level settings and render the initial layout."""
        self.page.title = "StackWise AI"
        self.page.bgcolor = PAGE_BG
        self.page.padding = 0
        self.page.window_min_width = 1200
        self.page.window_min_height = 820
        self.page.theme = ft.Theme(color_scheme_seed="#4cc9f0", use_material3=True)
        self.page.theme_mode = ft.ThemeMode.DARK

        self.page.add(self._build_layout())
        self.render()

    def _build_layout(self) -> ft.Control:
        """Build the static shell layout: sidebar + content host."""
        main_surface = ft.Container(expand=True, padding=18, content=self.content_host)
        return ft.Container(
            expand=True,
            padding=18,
            bgcolor=PAGE_BG,
            content=ft.Row([self.sidebar_container, main_surface], spacing=18, expand=True, vertical_alignment=ft.CrossAxisAlignment.STRETCH),
        )

    def render(self) -> None:
        """Re-render active sidebar and content sections."""
        self.sidebar_container.content = build_sidebar(self.active_view, self.navigate)
        self.content_host.content = self._build_view()
        self.page.update()

    def navigate(self, view: str) -> None:
        """Switch the active route-like view and render."""
        self.active_view = view
        self.render()

    def _build_view(self) -> ft.Control:
        if self.active_view == "dashboard":
            return build_dashboard_view(
                on_start_recommendation=lambda: self.navigate("recommendations"),
                on_open_chatbot=lambda: self.navigate("chat"),
            )

        if self.active_view == "recommendations":
            return build_recommendation_view(
                on_submit=self.run_recommendation,
                loading=self.recommendation_loading,
                result=self.recommendation_result,
                on_back_dashboard=lambda: self.navigate("dashboard"),
                settings=self.settings,
            )

        if self.active_view == "chat":
            return build_chat_view(
                messages=self.chat_messages,
                message_value=self.chat_input,
                typing=self.chat_typing,
                error_message=self.chat_error,
                on_send=self.run_chat,
                on_message_change=self.update_chat_input,
                on_back_dashboard=lambda: self.navigate("dashboard"),
            )

        return build_documentation_view(
            search_value=self.doc_search,
            items=self.doc_items,
            selected_item=self.selected_doc_item,
            error_message=self.doc_error,
            on_search_change=self.update_doc_search,
            on_select_item=self.select_doc_item,
            on_back_dashboard=lambda: self.navigate("dashboard"),
        )

    def update_chat_input(self, event: ft.ControlEvent) -> None:
        """Update controlled chat input state."""
        self.chat_input = str(event.control.value or "")

    async def run_chat(self, request: ChatRequest) -> None:
        """Submit a chat prompt and append response messages."""
        message = (request.message or "").strip()
        if not message:
            self.chat_error = "Please enter a message before sending."
            self.render()
            return

        self.chat_error = ""
        self.chat_messages.append({"role": "user", "sender": "You", "text": message})
        self.chat_input = ""
        self.chat_typing = True
        self.render()
        await asyncio.sleep(0)

        try:
            response = await asyncio.to_thread(self.chat_controller.handle_chat, ChatRequest(message=message))
            self.chat_messages.append({"role": "assistant", "sender": "StackWise AI", "text": response.answer})
        except Exception:
            self.chat_error = "Something went wrong while generating a chat response."
        self.chat_typing = False
        self.render()

    async def run_recommendation(self, request: RecommendationRequest) -> None:
        """Run recommendation workflow asynchronously and update result card."""
        self.recommendation_loading = True
        self.render()
        await asyncio.sleep(0)

        try:
            response = await asyncio.to_thread(self.recommendation_controller.handle_recommendation, request)
            self.recommendation_result = response
        except Exception:
            self.recommendation_result = RecommendationResponse(
                language="-",
                framework="-",
                model="-",
                explanation="Unexpected error while generating recommendation.",
                scores={},
            )
        self.recommendation_loading = False
        self.render()

    def update_doc_search(self, event: ft.ControlEvent) -> None:
        """Update documentation search query."""
        self.doc_search = str(event.control.value or "")
        self.render()

    def select_doc_item(self, item: str) -> None:
        """Set selected documentation item."""
        self.selected_doc_item = item
        self.render()


def build_app_shell(
    page: ft.Page,
    recommendation_controller: RecommendationController,
    chat_controller: ChatController,
    documentation_service: DocumentationService,
    settings: AppSettings,
) -> None:
    """Create and mount the main StackWise shell UI."""
    StackWiseAppShell(
        page=page,
        recommendation_controller=recommendation_controller,
        chat_controller=chat_controller,
        documentation_service=documentation_service,
        settings=settings,
    ).mount()
