import os
import platform

import flet as ft


def main(page: ft.Page) -> None:
    page.title = "UV Studio"
    page.theme_mode = ft.ThemeMode.DARK

    page.window.width = 1100
    page.window.height = 750
    page.window.min_width = 800
    page.window.min_height = 600

    page.add(
        ft.Text(
            "Welcome to UV Studio",
            size=32,
            weight=ft.FontWeight.BOLD,
        ),
        ft.Text("Your Python development toolkit."),
    )


def run() -> None:
    if platform.system() == "Darwin":
        if platform.machine() == "x86_64":
            os.environ.setdefault("FLET_NO_IMPELLER", "1")

    ft.run(main)


if __name__ == "__main__":
    run()
