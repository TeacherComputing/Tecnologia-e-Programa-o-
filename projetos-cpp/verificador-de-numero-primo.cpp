// Verificador de número primo
// ===========================
// Pequeno projeto em C++ para aulas de programação.
//
// O programa diz se um número é primo e, em seguida, lista
// todos os números primos de 2 até 100.
//
// Conceitos trabalhados:
// - função que retorna verdadeiro ou falso (bool)
// - resto da divisão com o operador %
// - laços de repetição aninhados (um dentro do outro)
//
// Como compilar e executar:
//   g++ verificador-de-numero-primo.cpp -o primos
//   ./primos
//
// Desafios para os alunos:
// 1. Listar os primos até um limite digitado pelo usuário.
// 2. Contar quantos primos existem até 1000.
// 3. Otimizar o teste parando na raiz quadrada do número.
#include <iostream>

// Um número é primo quando só é divisível por 1 e por ele mesmo.
bool ehPrimo(int numero) {
    if (numero < 2) return false;
    for (int divisor = 2; divisor < numero; divisor++) {
        if (numero % divisor == 0) {
            return false; // achou um divisor: não é primo
        }
    }
    return true;
}

int main() {
    int numero;

    std::cout << "=== Verificador de Número Primo ===\n";
    std::cout << "Digite um número inteiro: ";
    std::cin >> numero;

    if (ehPrimo(numero)) {
        std::cout << numero << " é um número primo. ✅\n";
    } else {
        std::cout << numero << " não é um número primo.\n";
    }

    std::cout << "\nNúmeros primos de 2 até 100:\n";
    for (int i = 2; i <= 100; i++) {
        if (ehPrimo(i)) {
            std::cout << i << " ";
        }
    }
    std::cout << "\n";

    return 0;
}
