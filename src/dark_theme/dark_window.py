
from src.interfaces.window import Window


class DarkWindow(Window):
    """Implementa uma janela do tema escuro."""

    def render(self) -> str:
        return "Sistema Dark - Janela escura"
