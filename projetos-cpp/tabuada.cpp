// Tabuada interativa
// ===================
// Pequeno projeto em C++ para aulas de programação.
//
// O programa pede um número e mostra a tabuada dele de 1 a 10.
// Depois, faz um mini-desafio: pergunta um resultado da tabuada
// e confere se o aluno acertou.
//
// Conceitos trabalhados:
// - entrada e saída com cin e cout
// - variáveis do tipo int
// - laço de repetição for
// - estrutura de decisão if / else
//
// Como compilar e executar:
//   g++ tabuada.cpp -o tabuada
//   ./tabuada
//
// Desafios para os alunos:
// 1. Mostrar a tabuada de todos os números de 1 a 10.
// 2. Fazer 5 perguntas no mini-desafio e contar os acertos.
// 3. Não deixar o usuário digitar número menor que 1.

#include <iostream>

int main() {
    int numero;

    std::cout << "=== Tabuada Interativa ===\n";
    std::cout << "Digite um número: ";
    std::cin >> numero;

    std::cout << "\nTabuada do " << numero << ":\n";
    for (int i = 1; i <= 10; i++) {
        std::cout << numero << " x " << i << " = " << numero * i << "\n";
    }

    // Mini-desafio
    int multiplicador = 7;
    int resposta;
    std::cout << "\nDesafio: quanto é " << numero << " x " << multiplicador << "? ";
    std::cin >> resposta;

    if (resposta == numero * multiplicador) {
        std::cout << "Parabéns, você acertou! 🎉\n";
    } else {
        std::cout << "Quase! O resultado é " << numero * multiplicador << ".\n";
    }

    return 0;
}
