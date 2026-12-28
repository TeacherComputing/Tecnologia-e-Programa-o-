"""
Analisador de notas da turma
============================
Projeto em Python para aulas de programação.

Você digita o nome e a nota de cada aluno (linha vazia encerra)
e o programa mostra: média da turma, maior e menor nota,
quantos foram aprovados, em recuperação e reprovados, e a
lista ordenada da maior para a menor nota.

Conceitos trabalhados:
- lista de tuplas (nome, nota)
- estatísticas com sum(), max(), min()
- contagem com condições
- ordenação com sorted() e reverse

Desafios para os alunos:
1. Mostrar a mediana das notas.
2. Salvar o relatório num arquivo de texto.
3. Separar as notas por bimestre.
4. Desenhar um gráfico de barras com caracteres.
"""


def ler_alunos():
    alunos = []
    print("Digite nome e nota de cada aluno. Nome vazio encerra.")
    while True:
        nome = input("Nome do aluno: ").strip()
        if not nome:
            break
        try:
            nota = float(input(f"Nota de {nome} (0 a 10): ").replace(",", "."))
        except ValueError:
            print("Nota inválida, aluno não cadastrado.")
            continue
        if not 0 <= nota <= 10:
            print("A nota precisa estar entre 0 e 10.")
            continue
        alunos.append((nome, nota))
    return alunos


def situacao(nota):
    if nota >= 7:
        return "aprovado"
    if nota >= 5:
        return "recuperação"
    return "reprovado"


def main():
    print("=== Analisador de Notas ===")
    alunos = ler_alunos()
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return
    notas = [nota for _, nota in alunos]
    print(f"\nAlunos: {len(alunos)}")
    print(f"Média da turma: {sum(notas) / len(notas):.2f}")
    print(f"Maior nota: {max(notas):.1f}   Menor nota: {min(notas):.1f}")
    for nome_situacao in ("aprovado", "recuperação", "reprovado"):
        quantidade = sum(1 for nota in notas if situacao(nota) == nome_situacao)
        print(f"{nome_situacao.capitalize()}: {quantidade}")
    print("\nDa maior para a menor nota:")
    for nome, nota in sorted(alunos, key=lambda aluno: aluno[1], reverse=True):
        print(f"  {nome}: {nota:.1f} ({situacao(nota)})")


if __name__ == "__main__":
    main()
