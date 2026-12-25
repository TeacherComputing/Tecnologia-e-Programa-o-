"""
Conversor de moedas
===================
Pequeno projeto em Python para aulas de programação.
Sugestão de um estudante nos comentários do @teachercomputing!

O programa converte valores entre real (R$), dólar (US$) e euro (€).
Como a cotação muda todo dia, quem usa informa a cotação atual —
assim o projeto nunca fica desatualizado.

Conceitos trabalhados:
- funções que recebem valores e retornam o resultado
- menu com laço while
- entrada de dados e conversão com float()
- formatação de valores em dinheiro com duas casas decimais

Desafios para os alunos:
1. Adicionar outras moedas, como libra esterlina e peso argentino.
2. Mostrar quanto a pessoa receberia já descontando uma taxa de 2%.
3. Guardar as cotações digitadas para não precisar repetir a cada
   conversão.
4. Buscar a cotação automaticamente na internet (biblioteca requests).
"""


def ler_valor(rotulo: str) -> float:
    """Lê um número aceitando vírgula ou ponto como separador decimal."""
    texto = input(rotulo).replace(",", ".")
    return float(texto)


def converter(valor: float, cotacao: float, multiplicar: bool) -> float:
    """
    Converte um valor usando a cotação informada.

    multiplicar=True:  de moeda estrangeira para real (valor x cotação)
    multiplicar=False: de real para moeda estrangeira (valor / cotação)
    """
    if multiplicar:
        return valor * cotacao
    return valor / cotacao


def main() -> None:
    print("=== Conversor de Moedas ===")
    print("Você informa a cotação do dia e o programa faz a conta.")

    while True:
        print()
        print("1 - Real para dólar")
        print("2 - Dólar para real")
        print("3 - Real para euro")
        print("4 - Euro para real")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            print("Até logo! 👋")
            break
        elif opcao == "1":
            valor = ler_valor("Valor em reais (R$): ")
            cotacao = ler_valor("Cotação do dólar hoje (R$): ")
            resultado = converter(valor, cotacao, multiplicar=False)
            print(f"R$ {valor:.2f} = US$ {resultado:.2f}")
        elif opcao == "2":
            valor = ler_valor("Valor em dólares (US$): ")
            cotacao = ler_valor("Cotação do dólar hoje (R$): ")
            resultado = converter(valor, cotacao, multiplicar=True)
            print(f"US$ {valor:.2f} = R$ {resultado:.2f}")
        elif opcao == "3":
            valor = ler_valor("Valor em reais (R$): ")
            cotacao = ler_valor("Cotação do euro hoje (R$): ")
            resultado = converter(valor, cotacao, multiplicar=False)
            print(f"R$ {valor:.2f} = € {resultado:.2f}")
        elif opcao == "4":
            valor = ler_valor("Valor em euros (€): ")
            cotacao = ler_valor("Cotação do euro hoje (R$): ")
            resultado = converter(valor, cotacao, multiplicar=True)
            print(f"€ {valor:.2f} = R$ {resultado:.2f}")
        else:
            print("Opção inválida. Digite um número de 0 a 4.")


if __name__ == "__main__":
    main()
