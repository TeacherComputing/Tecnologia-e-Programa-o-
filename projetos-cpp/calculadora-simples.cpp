// Calculadora simples
// ===================
// Pequeno projeto em C++ para aulas de programação.
//
// O programa mostra um menu com as quatro operações básicas
// e repete até o usuário escolher sair.
//
// Conceitos trabalhados:
// - funções para cada operação
// - menu com laço while
// - escolha com switch
// - cuidado com a divisão por zero
//
// Como compilar e executar:
//   g++ calculadora-simples.cpp -o calculadora
//   ./calculadora
//
// Desafios para os alunos:
// 1. Adicionar potência e raiz quadrada (biblioteca <cmath>).
// 2. Guardar o último resultado para usar na próxima conta.
// 3. Mostrar o histórico das contas feitas.
#include <iostream>

double somar(double a, double b) { return a + b; }
double subtrair(double a, double b) { return a - b; }
double multiplicar(double a, double b) { return a * b; }

int main() {
    int opcao = -1;

    std::cout << "=== Calculadora Simples ===\n";

    while (opcao != 0) {
        std::cout << "\n1 - Somar\n";
        std::cout << "2 - Subtrair\n";
        std::cout << "3 - Multiplicar\n";
        std::cout << "4 - Dividir\n";
        std::cout << "0 - Sair\n";
        std::cout << "Escolha uma opção: ";
        std::cin >> opcao;

        if (opcao == 0) {
            std::cout << "Até logo! 👋\n";
            break;
        }
        if (opcao < 1 || opcao > 4) {
            std::cout << "Opção inválida.\n";
            continue;
        }

        double a, b;
        std::cout << "Primeiro número: ";
        std::cin >> a;
        std::cout << "Segundo número: ";
        std::cin >> b;

        switch (opcao) {
            case 1:
                std::cout << a << " + " << b << " = " << somar(a, b) << "\n";
                break;
            case 2:
                std::cout << a << " - " << b << " = " << subtrair(a, b) << "\n";
                break;
            case 3:
                std::cout << a << " x " << b << " = " << multiplicar(a, b) << "\n";
                break;
            case 4:
                if (b == 0) {
                    std::cout << "Não é possível dividir por zero.\n";
                } else {
                    std::cout << a << " / " << b << " = " << a / b << "\n";
                }
                break;
        }
    }

    return 0;
}
