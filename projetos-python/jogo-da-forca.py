"""
Jogo da forca
=============
Pequeno projeto em Python para aulas de programação.

O computador sorteia uma palavra e você tenta adivinhar letra por
letra, com 6 chances de errar.

Conceitos trabalhados:
- sortear item de lista com random.choice()
- conjunto (set) para guardar letras tentadas
- montar texto com join()
- laço while com condição de vitória e derrota

Desafios para os alunos:
1. Adicionar temas de palavras (animais, informática, esportes).
2. Desenhar a forca com caracteres conforme os erros.
3. Não contar como erro repetir uma letra já tentada.
"""
import random

PALAVRAS = ["python", "computador", "teclado", "programacao",
            "internet", "algoritmo", "variavel", "funcao"]


def mostrar(palavra, tentadas):
    return " ".join(letra if letra in tentadas else "_" for letra in palavra)


def main():
    palavra = random.choice(PALAVRAS)
    tentadas = set()
    erros = 0
    print("=== Jogo da Forca ===")
    while erros < 6:
        print()
        print(mostrar(palavra, tentadas))
        print(f"Erros: {erros}/6  Letras tentadas: {sorted(tentadas)}")
        if all(letra in tentadas for letra in palavra):
            print(f"Parabéns! A palavra era {palavra}. 🎉")
            return
        letra = input("Digite uma letra: ").strip().lower()
        if len(letra) != 1:
            print("Digite só uma letra.")
            continue
        tentadas.add(letra)
        if letra not in palavra:
            erros += 1
            print("Essa letra não está na palavra.")
    print(f"Fim de jogo! A palavra era {palavra}.")


if __name__ == "__main__":
    main()
