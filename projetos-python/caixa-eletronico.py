"""
Simulador de caixa eletrônico
=============================
Pequeno projeto em Python para aulas de programação.

Simula uma conta com saldo inicial de R$ 1.000,00: consultar
saldo, depositar e sacar (sem deixar o saldo ficar negativo).

Conceitos trabalhados:
- variável guardando o saldo e mudando com o tempo
- validar valores antes de aceitar a operação
- formatar dinheiro com duas casas decimais
- menu com laço while

Desafios para os alunos:
1. Pedir uma senha de 4 dígitos antes de entrar.
2. Guardar o extrato das operações numa lista.
3. Cobrar uma taxa de R$ 2,00 por saque.
"""


def ler_valor(rotulo):
    return float(input(rotulo).replace(",", "."))


def main():
    saldo = 1000.00
    print("=== Caixa Eletrônico ===")
    while True:
        print()
        print("1 - Consultar saldo")
        print("2 - Depositar")
        print("3 - Sacar")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "0":
            print("Obrigado por usar nosso caixa! 👋")
            break
        elif opcao == "1":
            print(f"Seu saldo é R$ {saldo:.2f}")
        elif opcao == "2":
            valor = ler_valor("Valor do depósito (R$): ")
            if valor > 0:
                saldo += valor
                print(f"Depósito feito. Novo saldo: R$ {saldo:.2f}")
            else:
                print("Valor inválido.")
        elif opcao == "3":
            valor = ler_valor("Valor do saque (R$): ")
            if valor <= 0:
                print("Valor inválido.")
            elif valor > saldo:
                print("Saldo insuficiente para esse saque.")
            else:
                saldo -= valor
                print(f"Saque feito. Novo saldo: R$ {saldo:.2f}")
        else:
            print("Opção inválida. Digite um número de 0 a 3.")


if __name__ == "__main__":
    main()
