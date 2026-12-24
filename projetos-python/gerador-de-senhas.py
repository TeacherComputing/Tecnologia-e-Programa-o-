"""
Gerador de senhas seguras
=========================
Pequeno projeto em Python para aulas de programação e segurança digital.

O programa gera uma senha aleatória com letras, números e símbolos.
Usamos o módulo `secrets`, que é o recomendado para senhas, em vez do
módulo `random`, feito para simulações e jogos.

Conceitos trabalhados:
- módulos da biblioteca padrão (string e secrets)
- funções com parâmetros e retorno
- laços de repetição e junção de textos com join()
- por que senhas longas são mais seguras

Desafios para os alunos:
1. Perguntar ao usuário o tamanho da senha.
2. Gerar 5 senhas de uma vez e deixar o usuário escolher.
3. Criar uma função que avalia a força de uma senha digitada.
"""

import secrets
import string


def gerar_senha(tamanho: int = 16) -> str:
    """Gera uma senha aleatória com o tamanho informado."""
    caracteres = string.ascii_letters + string.digits + "!@#$%&*()-_=+"
    return "".join(secrets.choice(caracteres) for _ in range(tamanho))


def main() -> None:
    print("=== Gerador de Senhas Seguras ===")
    print("Dica: senha boa é senha longa e diferente para cada conta.")
    print()
    for numero in range(1, 4):
        print(f"Opção {numero}: {gerar_senha()}")
    print()
    print("Guarde a senha escolhida em um gerenciador de senhas,")
    print("nunca em um papel colado no monitor. 😉")


if __name__ == "__main__":
    main()
