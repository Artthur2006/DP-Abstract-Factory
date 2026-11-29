
from src.interfaces.text_field import TextField


class LightTextField(TextField):
    """Implementa um campo de texto do tema claro."""

    def render(self) -> str:
        return "Campo de texto: Fundo branco, borda cinza"

    def submit(self, text: str) -> str:
        return f"Texto recebido pelo campo Light: {text}"
