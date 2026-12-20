import os
import subprocess
from tabulate import tabulate
from personagens import Especial


def limpar_tela():
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True)


def ler_inteiro(mensagem):
    # evita que o programa quebre se o jogador digitar algo que não é número
    while True:
        entrada = input(mensagem).strip()
        if entrada.isdigit():
            return int(entrada)
        print("Entrada inválida! Digite um número.")


def time_vivo(time):
    return [p for p in time if p.esta_vivo()]


def mostrar_time(time, titulo):
    linhas = []
    for p in time:
        status = "Vivo" if p.esta_vivo() else "Derrotado"
        especial_pronto = "Sim" if isinstance(p, Especial) and p.pode_usar_especial() else "Não"
        linhas.append([p.nome, p.vida, p.energia, p.defesa, especial_pronto, status])
    print(f"\n--- {titulo} ---")
    print(tabulate(linhas, headers=["Nome", "Vida", "Energia", "Defesa", "Especial pronto?", "Status"],
                    tablefmt="grid"))


def escolher_personagem(time, mensagem):
    vivos = time_vivo(time)
    for idx, p in enumerate(vivos, start=1):
        print(f"{idx}. {p.nome} (Vida: {p.vida}, Energia: {p.energia})")
    while True:
        escolha = ler_inteiro(mensagem)
        if 1 <= escolha <= len(vivos):
            return vivos[escolha - 1]
        print("Escolha inválida!")


def escolher_alvos(time_inimigo, quantidade):
    vivos = time_vivo(time_inimigo)
    quantidade = min(quantidade, len(vivos))
    disponiveis = vivos.copy()
    alvos = []
    for i in range(quantidade):
        print(f"\nEscolha o alvo {i + 1} de {quantidade}:")
        for idx, p in enumerate(disponiveis, start=1):
            print(f"{idx}. {p.nome} (Vida: {p.vida})")
        while True:
            escolha = ler_inteiro("Insira o número do alvo: ")
            if 1 <= escolha <= len(disponiveis):
                alvos.append(disponiveis.pop(escolha - 1))
                break
            print("Escolha inválida!")
    return alvos


def jogar_turno(numero_jogador, time_atual, time_inimigo):
    limpar_tela()
    print(f"=== Turno do Jogador {numero_jogador} ===")
    mostrar_time(time_atual, f"Seu time (Jogador {numero_jogador})")
    mostrar_time(time_inimigo, "Time inimigo")

    print("\nEscolha o personagem que irá agir:")
    atacante = escolher_personagem(time_atual, "Insira o número do personagem: ")

    pode_especial = isinstance(atacante, Especial) and atacante.pode_usar_especial()
    print(f"\n{atacante.nome} está pronto para agir!")
    print(f"1. Ataque normal ({atacante.nome_ataque})")
    if pode_especial:
        print(f"2. Especial: {atacante.nome_especial}")
    else:
        print("2. Especial (indisponível - energia insuficiente)")

    while True:
        opcao = ler_inteiro("Escolha a ação: ")
        if opcao == 1:
            alvo = escolher_alvos(time_inimigo, 1)[0]
            dano = atacante.atacando(atacante.ataque, alvo)
            print(f"\n{atacante.nome} atacou {alvo.nome} com {atacante.nome_ataque}, causando {dano} de dano!")
            break
        elif opcao == 2 and pode_especial:
            alvos = escolher_alvos(time_inimigo, atacante.alvos_especial)
            resultados = atacante.usando_especial(alvos)
            print(f"\n{atacante.nome} usou {atacante.nome_especial}!")
            for nome, dano in resultados:
                print(f" - {nome} sofreu {dano} de dano")
            break
        else:
            print("Opção inválida!")

    # Regra do jogo: energia especial recarrega (+5) conforme o passar dos turnos
    for p in time_vivo(time_atual) + time_vivo(time_inimigo):
        p.recarregar_energia(5)

    input("\nPressione Enter para continuar...")
