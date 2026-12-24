"""
Quiz de informática
===================
Pequeno projeto em Python para aulas de programação.

O programa faz perguntas de múltipla escolha sobre informática,
confere cada resposta e mostra a pontuação final.

Conceitos trabalhados:
- listas de dicionários para guardar perguntas e respostas
- laço for com enumerate()
- comparação de textos sem diferenciar maiúsculas (upper)
- contagem de pontos

Desafios para os alunos:
1. Adicionar mais 5 perguntas ao quiz.
2. Embaralhar a ordem das perguntas com random.shuffle().
3. Mostrar uma mensagem diferente conforme a pontuação final.
"""

PERGUNTAS = [
    {
        "pergunta": "Qual é a função da CPU em um computador?",
        "alternativas": ["Guardar arquivos", "Processar instruções", "Mostrar imagens", "Conectar à internet"],
        "correta": "B",
    },
    {
        "pergunta": "O que significa a sigla HTML?",
        "alternativas": ["Linguagem de marcação de hipertexto", "Programa de edição de fotos", "Tipo de memória", "Rede sem fio"],
        "correta": "A",
    },
    {
        "pergunta": "Qual destes é um sistema operacional?",
        "alternativas": ["Word", "Chrome", "Linux", "Photoshop"],
        "correta": "C",
    },
    {
        "pergunta": "Quantos bits tem 1 byte?",
        "alternativas": ["2", "4", "8", "16"],
        "correta": "C",
    },
    {
        "pergunta": "Qual prática ajuda a proteger suas contas?",
        "alternativas": ["Usar a mesma senha em tudo", "Ativar a verificação em duas etapas", "Compartilhar a senha com amigos", "Anotar a senha no monitor"],
        "correta": "B",
    },
]


def main() -> None:
    print("=== Quiz de Informática ===")
    pontos = 0
    letras = ["A", "B", "C", "D"]

    for numero, item in enumerate(PERGUNTAS, start=1):
        print(f"\n{numero}. {item['pergunta']}")
        for letra, alternativa in zip(letras, item["alternativas"]):
            print(f"   {letra}) {alternativa}")

        resposta = input("Sua resposta (A, B, C ou D): ").strip().upper()
        if resposta == item["correta"]:
            print("Correto! ✅")
            pontos += 1
        else:
            print(f"Não foi dessa vez. A resposta certa era {item['correta']}.")

    print(f"\nPontuação final: {pontos} de {len(PERGUNTAS)}")


if __name__ == "__main__":
    main()
