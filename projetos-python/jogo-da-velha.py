"""
Jogo da velha
=============
Projeto em Python para aulas de programação.

Você joga com X contra o computador (O). O tabuleiro usa as
posições de 1 a 9. O computador joga de forma simples: tenta
vencer, tenta bloquear você e, se não der, escolhe ao acaso.

Conceitos trabalhados:
- lista representando o tabuleiro 3x3
- verificar linhas, colunas e diagonais
- funções que testam jogadas sem alterar o jogo
- laço do jogo com turnos

Desafios para os alunos:
1. Modo dois jogadores no mesmo teclado.
2. Placar de vitórias entre várias partidas.
3. Deixar o computador impossível de vencer.
4. Tabuleiro maior, 4x4.
"""

import random

LINHAS_VITORIA = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
                  (0, 3, 6), (1, 4, 7), (2, 5, 8),
                  (0, 4, 8), (2, 4, 6)]


def mostrar(tabuleiro):
    for i in range(0, 9, 3):
        celulas = [tabuleiro[j] if tabuleiro[j] != " " else str(j + 1)
                   for j in range(i, i + 3)]
        print(" " + " | ".join(celulas))
        if i < 6:
            print("---+---+---")


def vencedor(tabuleiro):
    for a, b, c in LINHAS_VITORIA:
        if tabuleiro[a] != " " and tabuleiro[a] == tabuleiro[b] == tabuleiro[c]:
            return tabuleiro[a]
    return None


def jogada_que_vence(tabuleiro, simbolo):
    """Retorna a posição que completa três, ou None."""
    for posicao in range(9):
        if tabuleiro[posicao] == " ":
            tabuleiro[posicao] = simbolo
            ganhou = vencedor(tabuleiro) == simbolo
            tabuleiro[posicao] = " "
            if ganhou:
                return posicao
    return None


def jogada_computador(tabuleiro):
    posicao = jogada_que_vence(tabuleiro, "O")      # tenta vencer
    if posicao is None:
        posicao = jogada_que_vence(tabuleiro, "X")  # tenta bloquear
    if posicao is None and tabuleiro[4] == " ":
        posicao = 4                                  # pega o centro
    if posicao is None:
        livres = [i for i in range(9) if tabuleiro[i] == " "]
        posicao = random.choice(livres)
    tabuleiro[posicao] = "O"
    print(f"Computador jogou na posição {posicao + 1}.")


def main():
    tabuleiro = [" "] * 9
    print("=== Jogo da Velha ===")
    print("Você é o X. Escolha posições de 1 a 9.")
    while True:
        mostrar(tabuleiro)
        try:
            posicao = int(input("Sua jogada (1-9): ")) - 1
        except ValueError:
            print("Digite um número de 1 a 9.")
            continue
        if not 0 <= posicao <= 8 or tabuleiro[posicao] != " ":
            print("Posição inválida ou ocupada.")
            continue
        tabuleiro[posicao] = "X"
        if vencedor(tabuleiro) == "X":
            mostrar(tabuleiro)
            print("Você venceu! 🎉")
            break
        if " " not in tabuleiro:
            mostrar(tabuleiro)
            print("Deu velha! Empate.")
            break
        jogada_computador(tabuleiro)
        if vencedor(tabuleiro) == "O":
            mostrar(tabuleiro)
            print("O computador venceu. Tente de novo!")
            break
        if " " not in tabuleiro:
            mostrar(tabuleiro)
            print("Deu velha! Empate.")
            break


if __name__ == "__main__":
    main()
