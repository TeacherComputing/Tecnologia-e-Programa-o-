"""
Cronômetro de estudos (Pomodoro)
================================
Projeto em Python para aulas de programação.

A técnica Pomodoro alterna blocos de foco (ex.: 25 minutos) com
pausas curtas (5 minutos). O programa pergunta os tempos e
quantos ciclos você quer, e conta regressivamente na tela.
Para testar sem esperar, use tempos bem curtos, tipo 0.05
minutos (3 segundos).

Conceitos trabalhados:
- time.sleep() para esperar 1 segundo
- converter minutos para segundos
- formatar tempo mm:ss com :02d
- repetir ciclos com for

Desafios para os alunos:
1. Tocar um som ao fim de cada bloco.
2. Pausa longa a cada 4 ciclos.
3. Registrar quantos ciclos foram concluídos no dia.
4. Permitir pausar com a tecla Enter.
"""

import time


def formatar(segundos):
    return f"{segundos // 60:02d}:{segundos % 60:02d}"


def contar(segundos, rotulo):
    """Conta regressivamente; retorna os segundos contados."""
    print(f"{rotulo}: {formatar(segundos)}")
    restantes = segundos
    while restantes > 0:
        time.sleep(1)
        restantes -= 1
        print(f"\r{rotulo}: {formatar(restantes)}", end="", flush=True)
    print(f"\r{rotulo} terminou! ⏰")
    return segundos


def ler_minutos(rotulo, padrao):
    texto = input(f"{rotulo} (Enter = {padrao}): ").strip()
    if not texto:
        return padrao
    try:
        valor = float(texto.replace(",", "."))
    except ValueError:
        print("Valor inválido, usando o padrão.")
        return padrao
    return valor if valor > 0 else padrao


def main():
    print("=== Pomodoro de Estudos ===")
    foco = ler_minutos("Minutos de foco", 25)
    pausa = ler_minutos("Minutos de pausa", 5)
    try:
        ciclos = int(input("Quantos ciclos? (Enter = 4): ") or 4)
    except ValueError:
        ciclos = 4
    if ciclos < 1:
        ciclos = 1
    for ciclo in range(1, ciclos + 1):
        print(f"\n--- Ciclo {ciclo} de {ciclos} ---")
        contar(round(foco * 60), "🎯 Foco")
        if ciclo < ciclos:
            contar(round(pausa * 60), "☕ Pausa")
    print(f"\nParabéns! Você completou {ciclos} ciclo(s) de estudo. 🎉")


if __name__ == "__main__":
    main()
