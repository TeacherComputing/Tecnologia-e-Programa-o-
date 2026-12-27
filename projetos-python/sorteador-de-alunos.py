"""
Sorteador de alunos
===================
Pequeno projeto em Python para aulas de programação.

Você digita os nomes dos alunos e o programa sorteia quem vai
apresentar, sem repetir quem já foi sorteado.

Conceitos trabalhados:
- lista de nomes digitados pelo usuário
- embaralhar com random.shuffle()
- retirar item da lista com pop()
- laço while até a lista acabar

Desafios para os alunos:
1. Ler os nomes de um arquivo de texto da turma.
2. Sortear duplas em vez de um aluno por vez.
3. Mostrar quantos alunos ainda faltam sortear.
"""
import random


def main():
    print("=== Sorteador de Alunos ===")
    print("Digite os nomes, um por linha. Linha vazia termina.")
    alunos = []
    while True:
        nome = input("Nome do aluno: ").strip()
        if nome == "":
            break
        alunos.append(nome)
    if not alunos:
        print("Nenhum nome digitado.")
        return
    random.shuffle(alunos)
    print()
    print("Aperte Enter para sortear o próximo aluno.")
    while alunos:
        input()
        sorteado = alunos.pop()
        print(f"🎲 Sorteado: {sorteado}  (faltam {len(alunos)})")
    print("Todos os alunos foram sorteados!")


if __name__ == "__main__":
    main()
