
from src.interfaces.button import Button


class DarkButton(Button):
    """Implementa um botão do tema escuro."""

    def render(self) -> str:
        return "Botão: Fundo preto, texto branco"

    def click(self) -> str:
        return "Clique no botão Dark realizado com sucesso!"
