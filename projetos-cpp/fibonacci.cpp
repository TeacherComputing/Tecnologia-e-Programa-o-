/*
  Sequência de Fibonacci
  ======================
  Pequeno projeto em C++ para aulas de programação.

  Mostra os primeiros termos da sequência em que cada número
  é a soma dos dois anteriores: 0, 1, 1, 2, 3, 5, 8, 13...

  Conceitos trabalhados:
  - laço for contando os termos
  - duas variáveis que avançam juntas (a e b)
  - long long para números grandes

  Desafios para os alunos:
  1. Mostrar a soma de todos os termos exibidos.
  2. Parar quando o termo passar de um valor escolhido.
  3. Descobrir em que posição aparece um número dado.
*/
#include <iostream>
using namespace std;

int main() {
    int quantidade;
    cout << "=== Sequencia de Fibonacci ===" << endl;
    cout << "Quantos termos voce quer ver? ";
    cin >> quantidade;

    long long a = 0, b = 1;
    for (int i = 0; i < quantidade; i++) {
        cout << a;
        if (i < quantidade - 1) cout << ", ";
        long long proximo = a + b;
        a = b;
        b = proximo;
    }
    cout << endl;
    return 0;
}
