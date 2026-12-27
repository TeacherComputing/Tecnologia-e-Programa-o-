/*
  Conversor decimal para binário
  ==============================
  Pequeno projeto em C++ para aulas de programação.

  Você digita um número decimal e o programa mostra o mesmo
  número em binário, do jeitinho que o computador enxerga.

  Conceitos trabalhados:
  - resto da divisão com o operador %
  - divisão inteira repetida com laço while
  - montar o resultado como texto (string)

  Desafios para os alunos:
  1. Converter também de binário para decimal.
  2. Mostrar o número em hexadecimal.
  3. Contar quantos bits o número usa.
*/
#include <iostream>
#include <string>
using namespace std;

int main() {
    int numero;
    cout << "=== Conversor Decimal para Binario ===" << endl;
    cout << "Digite um numero inteiro positivo: ";
    cin >> numero;

    if (numero < 0) {
        cout << "Digite um numero positivo." << endl;
        return 0;
    }
    if (numero == 0) {
        cout << "0 em binario e 0" << endl;
        return 0;
    }

    string binario = "";
    int resto = numero;
    while (resto > 0) {
        // O resto da divisão por 2 é o próximo bit (0 ou 1)
        binario = char('0' + (resto % 2)) + binario;
        resto = resto / 2;
    }

    cout << numero << " em binario e " << binario << endl;
    return 0;
}
