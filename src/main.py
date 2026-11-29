
from src.application.application import Application
from src.light_theme.light_factory import LightFactory
from src.dark_theme.dark_factory import DarkFactory


def main() -> None:
    """Inicia o sistema e permite selecionar o tema."""

    while True:
        print("\n" + "=" * 45)
        print("SISTEMA DE INTERFACE")
        print("=" * 45)

        print("1 - Tema Light")
        print("2 - Tema Dark")
        print("3 - Encerrar")

        option = input("\nEscolha o tema: ").strip()

        if option == "1":
            factory = LightFactory()

        elif option == "2":
            factory = DarkFactory()

        elif option == "3":
            print("\nEncerrando o sistema...")
            break

        else:
            print("\nOpção inválida. Tente novamente.")
            continue

        application = Application(factory)
        application.run()


if __name__ == "__main__":
    main()
