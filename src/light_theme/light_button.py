
from src.interfaces.button import Button


class LightButton(Button):
    """Implementa um botão do tema claro."""

    def render(self) -> str:
        return "Botão: Fundo branco, texto preto"

    def click(self) -> str:
        return "Clique no botão Light realizado com sucesso!"
