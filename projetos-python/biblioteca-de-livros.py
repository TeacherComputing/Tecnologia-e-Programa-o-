"""
Biblioteca de livros
====================
Projeto em Python para aulas de programação.

Cadastra livros (título e autor), empresta para um aluno,
recebe a devolução e busca por título ou autor. Os dados ficam
salvos no arquivo biblioteca.txt.

Conceitos trabalhados:
- lista de dicionários com estado (disponível/emprestado)
- arquivo de texto para guardar os dados
- busca ignorando maiúsculas
- validar antes de emprestar/devolver

Desafios para os alunos:
1. Guardar a data do empréstimo e cobrar atraso.
2. Mostrar só os livros emprestados.
3. Não cadastrar o mesmo título duas vezes.
4. Contar quantos livros cada aluno pegou.
"""

ARQUIVO = "biblioteca.txt"


def carregar():
    livros = []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                partes = linha.strip().split("|")
                if len(partes) == 3:
                    livros.append({"titulo": partes[0], "autor": partes[1],
                                   "emprestado_para": partes[2]})
    except FileNotFoundError:
        pass
    return livros


def salvar(livros):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        for livro in livros:
            arquivo.write(f"{livro['titulo']}|{livro['autor']}|"
                          f"{livro['emprestado_para']}\n")


def mostrar(livros):
    if not livros:
        print("Nenhum livro.")
        return
    for numero, livro in enumerate(livros, start=1):
        if livro["emprestado_para"]:
            situacao = f"emprestado para {livro['emprestado_para']}"
        else:
            situacao = "disponível"
        print(f"{numero}. {livro['titulo']} — {livro['autor']} [{situacao}]")


def escolher(livros, rotulo):
    mostrar(livros)
    try:
        numero = int(input(rotulo))
    except ValueError:
        return None
    if 1 <= numero <= len(livros):
        return livros[numero - 1]
    return None


def main():
    livros = carregar()
    print("=== Biblioteca de Livros ===")
    while True:
        print("\n1 - Listar livros\n2 - Cadastrar livro\n3 - Emprestar\n"
              "4 - Devolver\n5 - Buscar\n0 - Sair")
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "0":
            salvar(livros)
            print("Biblioteca salva. Até logo! 👋")
            break
        elif opcao == "1":
            mostrar(livros)
        elif opcao == "2":
            titulo = input("Título: ").strip()
            autor = input("Autor: ").strip()
            if not titulo or not autor:
                print("Título e autor são obrigatórios.")
            else:
                livros.append({"titulo": titulo, "autor": autor,
                               "emprestado_para": ""})
                salvar(livros)
                print(f"Livro '{titulo}' cadastrado! ✅")
        elif opcao == "3":
            livro = escolher(livros, "Número do livro: ")
            if livro is None:
                print("Número inválido.")
            elif livro["emprestado_para"]:
                print(f"Já está emprestado para {livro['emprestado_para']}.")
            else:
                aluno = input("Nome do aluno: ").strip()
                if aluno:
                    livro["emprestado_para"] = aluno
                    salvar(livros)
                    print(f"'{livro['titulo']}' emprestado para {aluno}. 📚")
        elif opcao == "4":
            livro = escolher(livros, "Número do livro: ")
            if livro is None:
                print("Número inválido.")
            elif not livro["emprestado_para"]:
                print("Esse livro já está na biblioteca.")
            else:
                livro["emprestado_para"] = ""
                salvar(livros)
                print(f"'{livro['titulo']}' devolvido. Obrigado! ✅")
        elif opcao == "5":
            termo = input("Buscar por título ou autor: ").strip().lower()
            achados = [l for l in livros
                       if termo in l["titulo"].lower()
                       or termo in l["autor"].lower()]
            mostrar(achados)
        else:
            print("Opção inválida. Digite um número de 0 a 5.")


if __name__ == "__main__":
    main()
