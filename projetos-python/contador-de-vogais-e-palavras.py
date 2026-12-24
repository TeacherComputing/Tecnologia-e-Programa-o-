"""
Contador de vogais e palavras
=============================
Pequeno projeto em Python para aulas de programação.

O programa analisa um texto digitado pelo usuário e mostra quantas
palavras, vogais, consoantes e caracteres ele tem.

Conceitos trabalhados:
- textos (strings) e o método lower()
- laço for percorrendo cada caractere
- contadores
- separar palavras com split()

Desafios para os alunos:
1. Contar também quantos espaços e sinais de pontuação existem.
2. Mostrar qual é a palavra mais longa do texto.
3. Contar quantas vezes uma letra escolhida aparece.
"""

VOGAIS = "aeiouáàâãéêíóôõúü"


def analisar(texto: str) -> dict:
    """Conta palavras, vogais, consoantes e caracteres de um texto."""
    vogais = 0
    consoantes = 0
    for caractere in texto.lower():
        if caractere in VOGAIS:
            vogais += 1
        elif caractere.isalpha():
            consoantes += 1
    return {
        "palavras": len(texto.split()),
        "vogais": vogais,
        "consoantes": consoantes,
        "caracteres": len(texto),
    }


def main() -> None:
    print("=== Contador de Vogais e Palavras ===")
    texto = input("Digite uma frase ou um pequeno texto: ").strip()
    if not texto:
        print("Você não digitou nada.")
        return

    resultado = analisar(texto)
    print()
    print(f"Palavras:   {resultado['palavras']}")
    print(f"Vogais:     {resultado['vogais']}")
    print(f"Consoantes: {resultado['consoantes']}")
    print(f"Caracteres: {resultado['caracteres']} (contando os espaços)")


if __name__ == "__main__":
    main()
