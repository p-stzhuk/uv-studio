import flet as ft

from uv_studio.ui.theme import Colors, build_dark_theme

NAVIGATION_ITEMS = {
    "new_project": {
        "label": "New Project",
        "description": "Configure a new Python project.",
    },
    "command_builder": {
        "label": "Command Builder",
        "description": "Build and preview uv commands for your Python projects.",
    },
    "workspaces": {
        "label": "Workspaces",
        "description": "Organize related Python packages in a uv workspace.",
    },
    "presets": {"label": "Presets", "description": "Presets for your projects"},
    "settings": {"label": "Settings", "description": "Settings for UV Studio"},
}


def configure_page(page: ft.Page) -> None:
    page.title = "UV Studio"
    page.theme_mode = ft.ThemeMode.DARK
    page.dark_theme = build_dark_theme()
    page.bgcolor = Colors.BACKGROUND

    page.window.width = 1100
    page.window.height = 750
    page.window.min_width = 800
    page.window.min_height = 600

    page_heading = ft.Text(
        "Welcome to UV Studio",
        size=32,
        weight=ft.FontWeight.BOLD,
    )
    page_description = ft.Text("Your Python development toolkit.")

    def build_navigation_button(label: str, description: str) -> ft.TextButton:
        def show_page(_event: ft.Event[ft.TextButton]) -> None:
            page_heading.value = label
            page_description.value = description

        return ft.TextButton(content=label, on_click=show_page)

    sidebar = ft.Container(
        bgcolor=Colors.SURFACE,
        width=220,
        content=ft.Column(
            controls=[
                build_navigation_button(
                    label=item["label"], description=item["description"]
                )
                for item in NAVIGATION_ITEMS.values()
            ]
        ),
    )

    main_content = ft.Column(controls=[page_heading, page_description], expand=True)

    status_bar = ft.Container(
        bgcolor=Colors.SURFACE,
        padding=8,
        content=ft.Text("Ready", color=Colors.SECONDARY_TEXT),
    )

    workspace = ft.Row(
        controls=[sidebar, main_content],
        expand=True,
        vertical_alignment=ft.CrossAxisAlignment.STRETCH,
    )
    page.add(workspace, status_bar)
