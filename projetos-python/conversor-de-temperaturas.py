"""
Conversor de temperaturas
=========================
Pequeno projeto em Python para aulas de programação.

O programa mostra um menu para converter entre Celsius, Fahrenheit
e Kelvin, e repete até o usuário escolher sair.

Conceitos trabalhados:
- funções que recebem um valor e retornam outro
- menu com laço while
- entrada de dados e conversão com float()
- fórmulas matemáticas no código

Desafios para os alunos:
1. Adicionar a conversão de Fahrenheit para Kelvin.
2. Impedir temperatura abaixo do zero absoluto (-273,15 °C).
3. Mostrar uma tabela de conversão de 0 °C a 100 °C, de 10 em 10.
"""


def celsius_para_fahrenheit(celsius: float) -> float:
    return celsius * 9 / 5 + 32


def fahrenheit_para_celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32) * 5 / 9


def celsius_para_kelvin(celsius: float) -> float:
    return celsius + 273.15


def ler_temperatura(rotulo: str) -> float:
    texto = input(rotulo).replace(",", ".")
    return float(texto)


def main() -> None:
    print("=== Conversor de Temperaturas ===")
    while True:
        print()
        print("1 - Celsius para Fahrenheit")
        print("2 - Fahrenheit para Celsius")
        print("3 - Celsius para Kelvin")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            print("Até logo! 👋")
            break
        elif opcao == "1":
            celsius = ler_temperatura("Temperatura em °C: ")
            print(f"{celsius:.1f} °C = {celsius_para_fahrenheit(celsius):.1f} °F")
        elif opcao == "2":
            fahrenheit = ler_temperatura("Temperatura em °F: ")
            print(f"{fahrenheit:.1f} °F = {fahrenheit_para_celsius(fahrenheit):.1f} °C")
        elif opcao == "3":
            celsius = ler_temperatura("Temperatura em °C: ")
            print(f"{celsius:.1f} °C = {celsius_para_kelvin(celsius):.2f} K")
        else:
            print("Opção inválida. Digite 0, 1, 2 ou 3.")


if __name__ == "__main__":
    main()
