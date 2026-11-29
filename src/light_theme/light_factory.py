
from src.interfaces.ui_factory import UIFactory
from src.interfaces.button import Button
from src.interfaces.text_field import TextField
from src.interfaces.window import Window

from src.light_theme.light_button import LightButton
from src.light_theme.light_text_field import LightTextField
from src.light_theme.light_window import LightWindow


class LightFactory(UIFactory):
    """Cria a família de componentes do tema claro."""

    def create_button(self) -> Button:
        return LightButton()

    def create_text_field(self) -> TextField:
        return LightTextField()

    def create_window(self) -> Window:
        return LightWindow()
