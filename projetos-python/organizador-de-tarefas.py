"""
Organizador de tarefas
======================
Pequeno projeto em Python para aulas de programação.
Sugestão de um estudante nos comentários do @teachercomputing!

O programa cadastra tarefas, marca como concluídas e salva tudo
num arquivo de texto (tarefas.txt). Assim, ao fechar e abrir de
novo, as tarefas continuam lá.

Conceitos trabalhados:
- lista de dicionários para guardar as tarefas
- leitura e escrita de arquivo de texto
- menu com laço while
- funções para organizar o código

Desafios para os alunos:
1. Adicionar uma data ou prazo para cada tarefa.
2. Mostrar quantas tarefas faltam concluir.
3. Apagar todas as tarefas já concluídas de uma vez.
4. Criar uma telinha com janela usando a biblioteca tkinter.
"""

ARQUIVO = "tarefas.txt"


def carregar_tarefas() -> list:
    """Lê as tarefas salvas no arquivo. Se não existir, começa vazio."""
    tarefas = []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()
                if linha:
                    # Cada linha é salva como: feita|texto da tarefa
                    feita, texto = linha.split("|", 1)
                    tarefas.append({"texto": texto, "feita": feita == "1"})
    except FileNotFoundError:
        pass  # primeira vez usando: ainda não há arquivo
    return tarefas


def salvar_tarefas(tarefas: list) -> None:
    """Grava todas as tarefas no arquivo de texto."""
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        for tarefa in tarefas:
            feita = "1" if tarefa["feita"] else "0"
            arquivo.write(f"{feita}|{tarefa['texto']}\n")


def listar_tarefas(tarefas: list) -> None:
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return
    for numero, tarefa in enumerate(tarefas, start=1):
        marca = "✔" if tarefa["feita"] else " "
        print(f"{numero}. [{marca}] {tarefa['texto']}")


def main() -> None:
    tarefas = carregar_tarefas()
    print("=== Organizador de Tarefas ===")

    while True:
        print()
        print("1 - Listar tarefas")
        print("2 - Adicionar tarefa")
        print("3 - Marcar tarefa como concluída")
        print("4 - Apagar tarefa")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            salvar_tarefas(tarefas)
            print("Tarefas salvas. Até logo! 👋")
            break
        elif opcao == "1":
            listar_tarefas(tarefas)
        elif opcao == "2":
            texto = input("Digite a tarefa: ").strip()
            if texto:
                tarefas.append({"texto": texto, "feita": False})
                salvar_tarefas(tarefas)
                print("Tarefa adicionada! ✅")
        elif opcao == "3":
            listar_tarefas(tarefas)
            numero = int(input("Número da tarefa concluída: "))
            if 1 <= numero <= len(tarefas):
                tarefas[numero - 1]["feita"] = True
                salvar_tarefas(tarefas)
                print("Muito bem, tarefa concluída! 🎉")
            else:
                print("Número inválido.")
        elif opcao == "4":
            listar_tarefas(tarefas)
            numero = int(input("Número da tarefa para apagar: "))
            if 1 <= numero <= len(tarefas):
                apagada = tarefas.pop(numero - 1)
                salvar_tarefas(tarefas)
                print(f"Tarefa apagada: {apagada['texto']}")
            else:
                print("Número inválido.")
        else:
            print("Opção inválida. Digite um número de 0 a 4.")


if __name__ == "__main__":
    main()
