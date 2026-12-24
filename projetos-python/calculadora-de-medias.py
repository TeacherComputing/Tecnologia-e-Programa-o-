"""
Calculadora de médias escolares
===============================
Pequeno projeto em Python para aulas de programação.

O programa pede o nome do aluno e as notas dos 4 bimestres,
calcula a média final e informa se o aluno foi aprovado,
ficou em recuperação ou foi reprovado.

Conceitos trabalhados:
- entrada de dados com input()
- conversão de texto para número com float()
- listas e a função sum()
- estruturas de decisão com if / elif / else
- formatação de números com f-strings

Desafios para os alunos:
1. Aceitar uma quantidade qualquer de notas (usar um laço while).
2. Mostrar também a maior e a menor nota.
3. Permitir cadastrar vários alunos e mostrar a média da turma.
"""


def ler_nota(bimestre: int) -> float:
    """Lê uma nota válida (entre 0 e 10) digitada pelo usuário."""
    while True:
        texto = input(f"Nota do {bimestre}º bimestre (0 a 10): ").replace(",", ".")
        try:
            nota = float(texto)
        except ValueError:
            print("Digite um número, por exemplo: 7.5")
            continue
        if 0 <= nota <= 10:
            return nota
        print("A nota precisa estar entre 0 e 10.")


def situacao(media: float) -> str:
    """Retorna a situação do aluno a partir da média final."""
    if media >= 7:
        return "Aprovado ✅"
    if media >= 5:
        return "Recuperação ⚠️"
    return "Reprovado ❌"


def main() -> None:
    print("=== Calculadora de Médias ===")
    nome = input("Nome do aluno: ").strip() or "Aluno"

    notas = [ler_nota(bimestre) for bimestre in range(1, 5)]
    media = sum(notas) / len(notas)

    print()
    print(f"Aluno: {nome}")
    print(f"Notas: {notas}")
    print(f"Média final: {media:.2f}")
    print(f"Situação: {situacao(media)}")


if __name__ == "__main__":
    main()
