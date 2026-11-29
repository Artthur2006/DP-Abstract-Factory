
from src.interfaces.ui_factory import UIFactory
from src.interfaces.button import Button
from src.interfaces.text_field import TextField


class Application:
    """Coordena a utilização dos componentes da interface."""

    def __init__(self, factory: UIFactory) -> None:
        self.factory = factory

    def run(self) -> None:
        """Cria e utiliza os componentes da família selecionada."""

        window = self.factory.create_window()
        button = self.factory.create_button()
        text_field = self.factory.create_text_field()

        print("\n" + "=" * 45)
        print(window.render())
        print("=" * 45)

        print(f"\n{button.render()}")
        print(text_field.render())

        self._interact_with_components(button, text_field)

    def _interact_with_components(
        self,
        button: Button,
        text_field: TextField
    ) -> None:
        """Gerencia as interações disponíveis na interface."""

        while True:
            print("\n" + "-" * 45)
            print("1 - Interagir com o botão")
            print("2 - Digitar no campo de texto")
            print("3 - Voltar ao menu")
            print("-" * 45)

            option = input("\nEscolha uma opção: ").strip()

            if option == "1":
                print(f"\n{button.click()}")

            elif option == "2":
                text = input("Digite algo: ")
                print(f"\n{text_field.submit(text)}")

            elif option == "3":
                break

            else:
                print("\nOpção inválida. Tente novamente.")
