
from abc import ABC, abstractmethod


class Button(ABC):
    """Define o contrato abstrato de um botão."""

    @abstractmethod
    def render(self) -> str:
        """Retorna a representação visual do botão."""
        pass

    @abstractmethod
    def click(self) -> str:
        """Executa a ação do botão."""
        pass
