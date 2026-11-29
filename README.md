
# DP - Abstract Factory

Projeto acadêmico desenvolvido em Python para demonstrar a aplicação do padrão de projeto criacional Abstract Factory (GoF).

## Objetivo

Desenvolver um sistema de interface que permita selecionar diferentes temas, mantendo a compatibilidade entre os componentes criados.

O sistema possui duas famílias de componentes:

- **Light:** botão, campo de texto e janela com características claras.
- **Dark:** botão, campo de texto e janela com características escuras.

## Design Pattern

O projeto utiliza o padrão Abstract Factory para criar famílias de objetos relacionados sem especificar suas classes concretas.

Cada fábrica concreta é responsável por criar uma família completa de componentes.

### Participantes

- **UIFactory:** fábrica abstrata.
- **LightFactory:** fábrica concreta do tema claro.
- **DarkFactory:** fábrica concreta do tema escuro.
- **Button:** produto abstrato de botão.
- **TextField:** produto abstrato de campo de texto.
- **Window:** produto abstrato de janela.
- **LightButton, LightTextField e LightWindow:** produtos concretos Light.
- **DarkButton, DarkTextField e DarkWindow:** produtos concretos Dark.
- **Application:** aplicação cliente que utiliza os produtos através da fábrica abstrata.

## Tecnologias

- Python 3.10+
- Programação Orientada a Objetos
- Biblioteca padrão do Python
- Classes abstratas (ABC)

Não são necessárias bibliotecas externas.

## Arquitetura

```text
src/
├── interfaces/
├── light_theme/
├── dark_theme/
├── application/
└── main.py
```

## Como executar

1. Instale o Python 3.10 ou superior.
2. Clone o repositório.
3. Abra o terminal na pasta raiz do projeto.
4. Execute:

```bash
python -m src.main
```

No Windows, também é possível utilizar:

```bash
py -m src.main
```

## Como utilizar

Após executar o programa:

1. Escolha o tema Light ou Dark.
2. Visualize os componentes criados.
3. Interaja com o botão.
4. Digite uma mensagem no campo de texto.
5. Retorne ao menu para selecionar outro tema.

## Princípios de qualidade

A implementação aplica conceitos de Clean Code e SOLID:

- SRP: responsabilidades bem definidas.
- OCP: possibilidade de adicionar novas famílias sem modificar a aplicação cliente.
- DIP: dependência de abstrações.
- Injeção de dependência pelo construtor.
- Nomenclatura significativa.
- Type Annotations.
- Classes coesas e métodos objetivos.

## Contexto acadêmico

Projeto desenvolvido para a disciplina de Design Patterns e Clean Code, utilizando o padrão Abstract Factory do catálogo GoF.
