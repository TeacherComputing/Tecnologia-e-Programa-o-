"""
Tradutor de código Morse
========================
Projeto em Python para aulas de programação.

Traduz texto para código Morse e código Morse de volta para
texto. No Morse, letras são separadas por espaço e palavras
por " / ". Exemplo: SOS vira ... --- ...

Conceitos trabalhados:
- dicionário letra → código
- inverter um dicionário com compreensão
- join() e split() para montar/desmontar texto
- ignorar acentos com unicodedata

Desafios para os alunos:
1. Piscar o Morse na tela com time.sleep().
2. Tocar bipes curtos e longos.
3. Adicionar os sinais de pontuação.
4. Criar um joguinho de adivinhar a letra pelo Morse.
"""

import unicodedata

MORSE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
    "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
    "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
    "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--",
    "4": "....-", "5": ".....", "6": "-....", "7": "--...",
    "8": "---..", "9": "----.",
}
TEXTO = {codigo: letra for letra, codigo in MORSE.items()}


def sem_acento(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto)
                   if unicodedata.category(c) != "Mn")


def para_morse(texto):
    palavras = []
    for palavra in sem_acento(texto).upper().split():
        letras = [MORSE[letra] for letra in palavra if letra in MORSE]
        if letras:
            palavras.append(" ".join(letras))
    return " / ".join(palavras)


def para_texto(morse):
    palavras = []
    for palavra in morse.strip().split("/"):
        letras = [TEXTO.get(codigo, "?") for codigo in palavra.split()]
        if letras:
            palavras.append("".join(letras))
    return " ".join(palavras)


def main():
    print("=== Tradutor Morse ===")
    while True:
        print("\n1 - Texto para Morse\n2 - Morse para texto\n0 - Sair")
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "0":
            print("Até logo! 👋")
            break
        elif opcao == "1":
            texto = input("Digite o texto: ")
            print(para_morse(texto) or "Nada para traduzir.")
        elif opcao == "2":
            morse = input("Digite o Morse (letras separadas por espaço): ")
            print(para_texto(morse) or "Nada para traduzir.")
        else:
            print("Opção inválida. Digite 0, 1 ou 2.")


if __name__ == "__main__":
    main()
