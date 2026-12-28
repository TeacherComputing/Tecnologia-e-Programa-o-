"""
Validador de CPF
================
Projeto em Python para aulas de programação.

Confere se um CPF é válido usando a regra oficial dos dígitos
verificadores. Aceita com ou sem pontuação (123.456.789-09 ou
só os 11 números). Atenção: válido aqui quer dizer que a conta
bate — não significa que o CPF existe de verdade!

Conceitos trabalhados:
- limpar texto mantendo só os dígitos
- laços com pesos decrescentes
- operador % (resto da divisão)
- função retornando True/False

Desafios para os alunos:
1. Gerar um CPF válido a partir de 9 números sorteados.
2. Validar também CNPJ (14 dígitos).
3. Formatar o CPF com pontos e traço na saída.
4. Explicar por que 111.111.111-11 é recusado.
"""


def somente_digitos(texto):
    return "".join(caractere for caractere in texto if caractere.isdigit())


def digito_verificador(numeros, peso_inicial):
    soma = 0
    for numero, peso in zip(numeros, range(peso_inicial, 1, -1)):
        soma += int(numero) * peso
    resto = soma % 11
    return 0 if resto < 2 else 11 - resto


def cpf_valido(cpf):
    numeros = somente_digitos(cpf)
    if len(numeros) != 11:
        return False
    if numeros == numeros[0] * 11:  # 000..., 111... etc. não valem
        return False
    primeiro = digito_verificador(numeros[:9], 10)
    segundo = digito_verificador(numeros[:10], 11)
    return primeiro == int(numeros[9]) and segundo == int(numeros[10])


def formatar(cpf):
    n = somente_digitos(cpf)
    return f"{n[:3]}.{n[3:6]}.{n[6:9]}-{n[9:]}"


def main():
    print("=== Validador de CPF ===")
    while True:
        cpf = input("Digite o CPF (vazio para sair): ").strip()
        if not cpf:
            print("Até logo! 👋")
            break
        if len(somente_digitos(cpf)) != 11:
            print("O CPF precisa ter 11 números.")
        elif cpf_valido(cpf):
            print(f"{formatar(cpf)} é um CPF válido ✅")
        else:
            print(f"{formatar(cpf)} NÃO é um CPF válido ❌")


if __name__ == "__main__":
    main()
