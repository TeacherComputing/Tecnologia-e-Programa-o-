/*
  Ordenador de números
  ====================
  Pequeno projeto em C++ para aulas de programação.

  Você digita vários números e o programa mostra todos em
  ordem crescente, usando o método da bolha (bubble sort).

  Conceitos trabalhados:
  - vetor (array) guardando vários números
  - dois laços for um dentro do outro
  - trocar valores de lugar com variável temporária

  Desafios para os alunos:
  1. Mostrar também em ordem decrescente.
  2. Mostrar o maior, o menor e a média dos números.
  3. Contar quantas trocas o método da bolha fez.
*/
#include <iostream>
using namespace std;

int main() {
    int quantidade;
    cout << "=== Ordenador de Numeros ===" << endl;
    cout << "Quantos numeros voce vai digitar? ";
    cin >> quantidade;

    int numeros[100];
    for (int i = 0; i < quantidade; i++) {
        cout << "Numero " << i + 1 << ": ";
        cin >> numeros[i];
    }

    // Método da bolha: compara vizinhos e troca se estiverem
    // fora de ordem, repetindo até tudo ficar ordenado.
    for (int i = 0; i < quantidade - 1; i++) {
        for (int j = 0; j < quantidade - 1 - i; j++) {
            if (numeros[j] > numeros[j + 1]) {
                int temp = numeros[j];
                numeros[j] = numeros[j + 1];
                numeros[j + 1] = temp;
            }
        }
    }

    cout << "Em ordem crescente: ";
    for (int i = 0; i < quantidade; i++) {
        cout << numeros[i];
        if (i < quantidade - 1) cout << ", ";
    }
    cout << endl;
    return 0;
}
