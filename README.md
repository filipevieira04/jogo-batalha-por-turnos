# Jogo de Batalha por Turnos

Este repositório contém um jogo de batalha medieval por turnos feito para dois jogadores

## Como rodar o projeto

1. Instale o [Python](https://www.python.org/downloads/) 3.8 ou superior.
2. Abra o terminal na pasta do projeto (onde estão os arquivos `main.py`, `functions.py` e `personagens.py`).
3. Instale a dependência do jogo:

```bash
python -m pip install tabulate
```

4. Execute o jogo:

No Windows:

```bash
python main.py
```

No Linux ou macOS, se necessário, use `python3`:

```bash
python3 main.py
```

O jogo é interativo e deve ser jogado por dois jogadores no mesmo terminal.

## Como funciona o jogo

* Cada Personagem vai ter: energia , ataque , vida , especial , nome , defesa ;

* Vão ser 5 personagens: Cavaleiro , Mago , Arqueiro , Ogro , Dragão;
                           
* Vão ser 2 Jogadores: Cada um começará com 10 fichas, que serão usadas para comprar os personagens acima ;

* Ganha quem derrotar todos os personagens do outro jogador ;

* O especial de cada personagem será recarregado (+5 de energia) conforme o passar dos turnos ;

* Em cada turno o jogador deve decidir qual personagem ele quer atacar e qual personagem ele usará (mas, dependendo do especial, o ataque pode ser múltiplo) ;

* Cada personagem terá uma defesa padrão automática;

## Estrutura do projeto

* `main.py`: arquivo principal do jogo, que deve ser executado para jogar. Mostra a tabela de personagens, faz a compra das tropas com as fichas de cada jogador e controla a alternância dos turnos até a vitória de um dos lados;

* `functions.py`: contém as funções auxiliares, como limpar a tela, ler números com validação, mostrar o time em formato de tabela, escolher personagem e alvos, e executar o turno de cada jogador;

* `personagens.py`: contém as classes dos personagens (`Personagem`, `Especial`, `Mago`, `Ogro`, `Dragao`, `Arqueiro` e `Cavaleiro`), com seus atributos, ataque, especial e recarga de energia;

* Biblioteca `tabulate`: instalada via `pip`, não faz parte dos arquivos do repositório.
