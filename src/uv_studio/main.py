import os
import platform

import flet as ft

from uv_studio.ui.app import configure_page


def run() -> None:
    if platform.system() == "Darwin" and platform.machine() == "x86_64":
        os.environ.setdefault("FLET_NO_IMPELLER", "1")

    ft.run(configure_page)


if __name__ == "__main__":
    run()
