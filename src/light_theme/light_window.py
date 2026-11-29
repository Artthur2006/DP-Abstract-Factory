
from src.interfaces.window import Window


class LightWindow(Window):
    """Implementa uma janela do tema claro."""

    def render(self) -> str:
        return "Sistema Light - Janela clara"
