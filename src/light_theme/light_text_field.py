
from src.interfaces.text_field import TextField


class DarkTextField(TextField):
    """Implementa um campo de texto do tema escuro."""

    def render(self) -> str:
        return "Campo de texto: Fundo preto, borda branca"

    def submit(self, text: str) -> str:
        return f"Texto recebido pelo campo Dark: {text}"
