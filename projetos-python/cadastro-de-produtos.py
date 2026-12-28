"""
Cadastro de produtos com estoque
================================
Projeto em Python para aulas de programação.

Cadastra produtos (nome, preço e quantidade), registra vendas
baixando o estoque, avisa quando um produto está acabando e
mostra o valor total guardado no estoque. Os dados ficam no
arquivo produtos.txt.

Conceitos trabalhados:
- lista de dicionários e arquivo de texto
- atualizar quantidade ao vender
- alerta com condição (estoque baixo)
- somar preço × quantidade de todos os itens

Desafios para os alunos:
1. Não vender mais do que há no estoque (já faz — teste!).
2. Buscar produto pelo nome.
3. Mostrar o produto mais caro.
4. Registrar a data de cada venda.
"""

ARQUIVO = "produtos.txt"
ESTOQUE_BAIXO = 5


def carregar():
    produtos = []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                partes = linha.strip().split("|")
                if len(partes) == 3:
                    produtos.append({"nome": partes[0],
                                     "preco": float(partes[1]),
                                     "quantidade": int(partes[2])})
    except FileNotFoundError:
        pass
    return produtos


def salvar(produtos):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        for p in produtos:
            arquivo.write(f"{p['nome']}|{p['preco']}|{p['quantidade']}\n")


def mostrar(produtos):
    if not produtos:
        print("Nenhum produto.")
        return
    for numero, p in enumerate(produtos, start=1):
        alerta = " ⚠️ estoque baixo!" if p["quantidade"] <= ESTOQUE_BAIXO else ""
        print(f"{numero}. {p['nome']} — R$ {p['preco']:.2f} — "
              f"{p['quantidade']} un.{alerta}")


def escolher(produtos):
    mostrar(produtos)
    try:
        numero = int(input("Número do produto: "))
    except ValueError:
        return None
    return produtos[numero - 1] if 1 <= numero <= len(produtos) else None


def main():
    produtos = carregar()
    print("=== Cadastro de Produtos ===")
    while True:
        print("\n1 - Listar produtos\n2 - Cadastrar produto\n"
              "3 - Vender\n4 - Repor estoque\n5 - Valor do estoque\n0 - Sair")
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "0":
            salvar(produtos)
            print("Produtos salvos. Até logo! 👋")
            break
        elif opcao == "1":
            mostrar(produtos)
        elif opcao == "2":
            nome = input("Nome do produto: ").strip()
            try:
                preco = float(input("Preço (R$): ").replace(",", "."))
                quantidade = int(input("Quantidade: "))
            except ValueError:
                print("Preço ou quantidade inválidos.")
                continue
            if not nome or preco <= 0 or quantidade < 0:
                print("Dados inválidos.")
            else:
                produtos.append({"nome": nome, "preco": preco,
                                 "quantidade": quantidade})
                salvar(produtos)
                print(f"Produto {nome} cadastrado! ✅")
        elif opcao == "3":
            produto = escolher(produtos)
            if produto is None:
                print("Número inválido.")
                continue
            try:
                vender = int(input("Quantas unidades vender? "))
            except ValueError:
                vender = 0
            if vender <= 0:
                print("Quantidade inválida.")
            elif vender > produto["quantidade"]:
                print(f"Estoque insuficiente: só há {produto['quantidade']}.")
            else:
                produto["quantidade"] -= vender
                salvar(produtos)
                print(f"Venda de R$ {vender * produto['preco']:.2f} feita! "
                      f"Restam {produto['quantidade']} un.")
        elif opcao == "4":
            produto = escolher(produtos)
            if produto is None:
                print("Número inválido.")
                continue
            try:
                repor = int(input("Quantas unidades entraram? "))
            except ValueError:
                repor = 0
            if repor > 0:
                produto["quantidade"] += repor
                salvar(produtos)
                print(f"Estoque de {produto['nome']}: {produto['quantidade']} un.")
            else:
                print("Quantidade inválida.")
        elif opcao == "5":
            total = sum(p["preco"] * p["quantidade"] for p in produtos)
            print(f"Valor total do estoque: R$ {total:.2f}")
        else:
            print("Opção inválida. Digite um número de 0 a 5.")


if __name__ == "__main__":
    main()
