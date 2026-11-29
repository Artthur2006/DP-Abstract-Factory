
from abc import ABC, abstractmethod

from src.interfaces.button import Button
from src.interfaces.text_field import TextField
from src.interfaces.window import Window


class UIFactory(ABC):
    """Define o contrato para criação de famílias de componentes."""

    @abstractmethod
    def create_button(self) -> Button:
        """Cria um botão da família correspondente."""
        pass

    @abstractmethod
    def create_text_field(self) -> TextField:
        """Cria um campo de texto da família correspondente."""
        pass

    @abstractmethod
    def create_window(self) -> Window:
        """Cria uma janela da família correspondente."""
        pass
