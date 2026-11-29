
from src.interfaces.ui_factory import UIFactory
from src.interfaces.button import Button
from src.interfaces.text_field import TextField
from src.interfaces.window import Window

from src.dark_theme.dark_button import DarkButton
from src.dark_theme.dark_text_field import DarkTextField
from src.dark_theme.dark_window import DarkWindow


class DarkFactory(UIFactory):
    """Cria a família de componentes do tema escuro."""

    def create_button(self) -> Button:
        return DarkButton()

    def create_text_field(self) -> TextField:
        return DarkTextField()

    def create_window(self) -> Window:
        return DarkWindow()
