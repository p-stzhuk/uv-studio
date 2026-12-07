import flet as ft


class Colors:
    BACKGROUND = "#101015"
    SURFACE = "#19191F"
    PRIMARY = "#8056C7"
    ACCENT = "#A78BFA"
    TEXT = "#FAFAFA"
    SECONDARY_TEXT = "#A1A1AA"
    BORDER = "#303038"
    SUCCESS = "#6EE7A1"
    ERROR = "#F87171"


def build_dark_theme() -> ft.Theme:
    color_scheme = ft.ColorScheme(
        primary=Colors.PRIMARY,
        surface=Colors.SURFACE,
        on_surface=Colors.TEXT,
        on_surface_variant=Colors.SECONDARY_TEXT,
    )
    return ft.Theme(color_scheme=color_scheme)
