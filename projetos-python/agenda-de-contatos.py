"""
Agenda de contatos
==================
Projeto em Python para aulas de programação.

Cadastra contatos (nome, telefone e e-mail), permite buscar por
parte do nome, listar em ordem alfabética e apagar. Tudo fica
salvo no arquivo contatos.txt, então continua lá ao reabrir.

Conceitos trabalhados:
- lista de dicionários
- leitura e escrita de arquivo de texto
- busca com "in" e lower() (ignora maiúsculas)
- ordenação com sorted() e key
- validação de entrada

Desafios para os alunos:
1. Editar o telefone de um contato existente.
2. Não deixar cadastrar dois contatos com o mesmo nome.
3. Mostrar quantos contatos existem na agenda.
4. Exportar a agenda para um arquivo .csv.
"""

ARQUIVO = "contatos.txt"


def carregar():
    contatos = []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                partes = linha.strip().split("|")
                if len(partes) == 3:
                    contatos.append({"nome": partes[0],
                                     "telefone": partes[1],
                                     "email": partes[2]})
    except FileNotFoundError:
        pass
    return contatos


def salvar(contatos):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        for c in contatos:
            arquivo.write(f"{c['nome']}|{c['telefone']}|{c['email']}\n")


def mostrar(contatos):
    if not contatos:
        print("Nenhum contato.")
        return
    for numero, c in enumerate(contatos, start=1):
        print(f"{numero}. {c['nome']} — {c['telefone']} — {c['email']}")


def main():
    contatos = carregar()
    print("=== Agenda de Contatos ===")
    while True:
        print("\n1 - Listar contatos\n2 - Adicionar contato\n"
              "3 - Buscar contato\n4 - Apagar contato\n0 - Sair")
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "0":
            salvar(contatos)
            print("Agenda salva. Até logo! 👋")
            break
        elif opcao == "1":
            mostrar(sorted(contatos, key=lambda c: c["nome"].lower()))
        elif opcao == "2":
            nome = input("Nome: ").strip()
            telefone = input("Telefone: ").strip()
            email = input("E-mail: ").strip()
            if not nome or not telefone:
                print("Nome e telefone são obrigatórios.")
            else:
                contatos.append({"nome": nome, "telefone": telefone,
                                 "email": email or "-"})
                salvar(contatos)
                print(f"Contato {nome} adicionado! ✅")
        elif opcao == "3":
            termo = input("Buscar por nome: ").strip().lower()
            achados = [c for c in contatos if termo in c["nome"].lower()]
            mostrar(achados)
        elif opcao == "4":
            mostrar(contatos)
            try:
                numero = int(input("Número do contato para apagar: "))
            except ValueError:
                print("Digite um número válido.")
                continue
            if 1 <= numero <= len(contatos):
                apagado = contatos.pop(numero - 1)
                salvar(contatos)
                print(f"Contato apagado: {apagado['nome']}")
            else:
                print("Número inválido.")
        else:
            print("Opção inválida. Digite um número de 0 a 4.")


if __name__ == "__main__":
    main()
