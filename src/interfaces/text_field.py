
from abc import ABC, abstractmethod


class TextField(ABC):
    """Define o contrato abstrato de um campo de texto."""

    @abstractmethod
    def render(self) -> str:
        """Retorna a representação visual do campo de texto."""
        pass

    @abstractmethod
    def submit(self, text: str) -> str:
        """Processa o texto informado pelo usuário."""
        pass
