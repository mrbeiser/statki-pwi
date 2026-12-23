from collections.abc import Callable

import surfaces.button
from surfaces.button import Button


def create_confirm_button(on_click: Callable[[], None]) -> Button:
    return surfaces.button.Button(
        725, 700, 150, 50, (220, 50, 120), "confirm", on_click=on_click
    )
