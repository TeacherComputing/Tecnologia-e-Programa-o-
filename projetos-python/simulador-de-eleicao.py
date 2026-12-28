"""
Simulador de eleição
====================
Projeto em Python para aulas de programação.

Cadastra candidatos, recebe os votos um a um (como numa urna),
aceita voto em branco e nulo, e no fim mostra a apuração com
porcentagens e um gráfico de barras feito com caracteres.

Conceitos trabalhados:
- dicionário candidato → votos
- contadores para branco e nulo
- porcentagem sobre o total
- gráfico de barras com repetição de caractere

Desafios para os alunos:
1. Segundo turno entre os dois mais votados.
2. Não deixar cadastrar candidato repetido.
3. Salvar o resultado num arquivo.
4. Mostrar quem venceu por bairro/turma.
"""


def cadastrar():
    candidatos = {}
    print("Digite os candidatos (nome vazio encerra).")
    while True:
        nome = input("Candidato: ").strip()
        if not nome:
            break
        if nome in candidatos:
            print("Esse candidato já está cadastrado.")
        else:
            candidatos[nome] = 0
    return candidatos


def votar(candidatos):
    nomes = list(candidatos)
    branco = nulo = 0
    print("\n--- Votação (0 encerra) ---")
    while True:
        for numero, nome in enumerate(nomes, start=1):
            print(f"{numero} - {nome}")
        print(f"{len(nomes) + 1} - Branco")
        print("0 - Encerrar votação")
        try:
            voto = int(input("Seu voto: "))
        except ValueError:
            print("Digite um número.")
            continue
        if voto == 0:
            break
        elif 1 <= voto <= len(nomes):
            candidatos[nomes[voto - 1]] += 1
            print("Voto registrado! 🗳️")
        elif voto == len(nomes) + 1:
            branco += 1
            print("Voto em branco registrado.")
        else:
            nulo += 1
            print("Voto nulo registrado.")
    return branco, nulo


def apurar(candidatos, branco, nulo):
    total = sum(candidatos.values()) + branco + nulo
    print("\n=== Apuração ===")
    if total == 0:
        print("Nenhum voto registrado.")
        return
    ordenados = sorted(candidatos.items(), key=lambda par: -par[1])
    for nome, votos in ordenados:
        porcentagem = votos / total * 100
        barra = "█" * round(porcentagem / 2)
        print(f"{nome}: {votos} voto(s) ({porcentagem:.1f}%) {barra}")
    print(f"Branco: {branco}   Nulo: {nulo}   Total: {total}")
    if ordenados and ordenados[0][1] > 0:
        empate = len(ordenados) > 1 and ordenados[0][1] == ordenados[1][1]
        if empate:
            print("Empate entre os primeiros colocados!")
        else:
            print(f"🏆 Vencedor: {ordenados[0][0]}")


def main():
    print("=== Simulador de Eleição ===")
    candidatos = cadastrar()
    if not candidatos:
        print("Nenhum candidato cadastrado.")
        return
    branco, nulo = votar(candidatos)
    apurar(candidatos, branco, nulo)


if __name__ == "__main__":
    main()
