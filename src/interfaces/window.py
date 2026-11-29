
from abc import ABC, abstractmethod


class Window(ABC):
    """Define o contrato abstrato de uma janela."""

    @abstractmethod
    def render(self) -> str:
        """Retorna a representação visual da janela."""
        pass
