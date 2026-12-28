"""
Controle de gastos pessoais
===========================
Projeto em Python para aulas de programação.

Registra entradas (salário, mesada...) e saídas (lanche,
transporte...) com categoria, e mostra o resumo: total que
entrou, total que saiu, saldo e gasto por categoria. Os dados
ficam salvos no arquivo gastos.txt.

Conceitos trabalhados:
- lista de dicionários e arquivo de texto
- somas com sum() e geradores
- agrupar valores num dicionário por categoria
- formatar dinheiro e validar valores

Desafios para os alunos:
1. Avisar quando o saldo ficar negativo.
2. Mostrar a maior despesa do mês.
3. Filtrar os gastos de uma categoria só.
4. Adicionar a data em cada lançamento.
"""

ARQUIVO = "gastos.txt"


def carregar():
    lancamentos = []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                partes = linha.strip().split("|")
                if len(partes) == 3:
                    lancamentos.append({"tipo": partes[0],
                                        "categoria": partes[1],
                                        "valor": float(partes[2])})
    except FileNotFoundError:
        pass
    return lancamentos


def salvar(lancamentos):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        for item in lancamentos:
            arquivo.write(f"{item['tipo']}|{item['categoria']}|{item['valor']}\n")


def ler_valor():
    try:
        return float(input("Valor (R$): ").replace(",", "."))
    except ValueError:
        return None


def resumo(lancamentos):
    entradas = sum(i["valor"] for i in lancamentos if i["tipo"] == "entrada")
    saidas = sum(i["valor"] for i in lancamentos if i["tipo"] == "saida")
    print(f"Entradas: R$ {entradas:.2f}")
    print(f"Saídas:   R$ {saidas:.2f}")
    print(f"Saldo:    R$ {entradas - saidas:.2f}")
    por_categoria = {}
    for item in lancamentos:
        if item["tipo"] == "saida":
            por_categoria[item["categoria"]] = \
                por_categoria.get(item["categoria"], 0) + item["valor"]
    if por_categoria:
        print("Gastos por categoria:")
        for categoria, total in sorted(por_categoria.items(),
                                       key=lambda par: -par[1]):
            print(f"  {categoria}: R$ {total:.2f}")


def main():
    lancamentos = carregar()
    print("=== Controle de Gastos ===")
    while True:
        print("\n1 - Registrar entrada\n2 - Registrar saída\n"
              "3 - Ver resumo\n4 - Listar lançamentos\n0 - Sair")
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "0":
            salvar(lancamentos)
            print("Dados salvos. Até logo! 👋")
            break
        elif opcao in ("1", "2"):
            categoria = input("Categoria (ex.: salário, lanche): ").strip()
            valor = ler_valor()
            if not categoria or valor is None or valor <= 0:
                print("Categoria e valor positivo são obrigatórios.")
            else:
                tipo = "entrada" if opcao == "1" else "saida"
                lancamentos.append({"tipo": tipo, "categoria": categoria,
                                    "valor": valor})
                salvar(lancamentos)
                print("Lançamento registrado! ✅")
        elif opcao == "3":
            resumo(lancamentos)
        elif opcao == "4":
            for item in lancamentos:
                sinal = "+" if item["tipo"] == "entrada" else "-"
                print(f"{sinal} R$ {item['valor']:.2f} ({item['categoria']})")
            if not lancamentos:
                print("Nenhum lançamento.")
        else:
            print("Opção inválida. Digite um número de 0 a 4.")


if __name__ == "__main__":
    main()
