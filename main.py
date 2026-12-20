from tabulate import tabulate
from functions import limpar_tela, ler_inteiro, time_vivo, jogar_turno
from personagens import Arqueiro, Cavaleiro, Dragao, Mago, Ogro


def main():
    print("Bem - vindos ao jogo ****** Batalha Mágica ******\n\n"
          "O jogo será em turnos então, antes de começar, tirem sortes para ver quem será "
          "o Jogador 1 (que começará primeiro) e quem será o Jogador 2")
    input("\nPressione Enter para continuar...")

    limpar_tela()

    print("Já decididos os jogadores vamos definir o exército de cada um! \n"
          "Vocês dois começarão inicialmente com 10 fichas e as usarão para adquirir suas tropas")
    cabecalho = ["Atributo", "Mago (1)", "Ogro (2)", "Dragão (3)", "Arqueiro (4)", "Cavaleiro (5)"]
    tabela = [
        ["Ataque Padrão", 10, 10, 12, 8, 8],
        ["Ataque Especial", 8, 10, 15, 15, 30],
        ["Alvos do Especial", 3, 3, 3, 2, 1],
        ["Defesa", 3, 5, 2, 3, 5],
        ["Energia do Especial", 20, 25, 30, 15, 25],
        ["Fichas Necessárias", 3, 4, 6, 1, 2],
    ]

    custos = {1: (3, "Mago"), 2: (4, "Ogro"), 3: (6, "Dragão"), 4: (1, "Arqueiro"), 5: (2, "Cavaleiro")}
    classes = {1: Mago, 2: Ogro, 3: Dragao, 4: Arqueiro, 5: Cavaleiro}

    jogador1 = []
    jogador2 = []

    for i in range(2):
        lista_temporaria = []
        # contadores resetados a cada jogador, então cada um começa
        # sua numeração do zero (Mago 1, Mago 2...) em vez de continuar do outro jogador
        contadores = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}

        print(f"\nAgora é a vez do Jogador {i + 1} escolher! Você possui 10 fichas. "
              "Para escolher o personagem, insira o número (que está em parênteses) correspondente ao personagem")
        print("Aqui estão os personagens, as características e os valores de cada um:\n")
        print(tabulate(tabela, headers=cabecalho, tablefmt="grid"))

        fichas = 10
        while fichas > 0:
            print(f"\nFichas restantes: {fichas}")
            p = ler_inteiro("Insira um número (1 a 5): ")

            if p not in custos:
                print("Número inválido! Digite entre 1 e 5.")
                continue

            custo, nome_tipo = custos[p]
            if fichas < custo:
                print(f"Você não tem fichas suficientes para o {nome_tipo}!")
                continue

            contadores[p] += 1
            nome = f"{nome_tipo} {contadores[p]} (J{i + 1})"
            objeto = classes[p](nome)
            lista_temporaria.append(objeto)
            fichas -= custo
            print(f"+1 {nome_tipo} ({nome})")

        input("\nPressione Enter para continuar...")

        if i == 0:
            jogador1 = lista_temporaria.copy()
        else:
            jogador2 = lista_temporaria.copy()

        limpar_tela()

    # menu interativo de batalha
    print("Exércitos formados! A batalha vai começar!")
    input("Pressione Enter para continuar...")

    times = [jogador1, jogador2]
    turno = 0

    while True:
        atual = turno % 2
        inimigo = 1 - atual

        jogar_turno(atual + 1, times[atual], times[inimigo])

        if not time_vivo(times[inimigo]):
            limpar_tela()
            print(f"🏆 O Jogador {atual + 1} venceu a batalha! 🏆")
            break

        turno += 1


if __name__ == "__main__":
    main()
