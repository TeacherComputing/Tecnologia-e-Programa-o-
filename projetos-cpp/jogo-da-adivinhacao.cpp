// Jogo da adivinhação
// ====================
// Pequeno projeto em C++ para aulas de programação.
//
// O computador sorteia um número de 1 a 100 e o jogador tenta
// adivinhar. A cada tentativa, o programa diz se o número secreto
// é maior ou menor, até o jogador acertar.
//
// Conceitos trabalhados:
// - números aleatórios com <random>
// - laço de repetição while
// - estruturas de decisão if / else if / else
// - contagem de tentativas
//
// Como compilar e executar:
//   g++ jogo-da-adivinhacao.cpp -o jogo
//   ./jogo
//
// Desafios para os alunos:
// 1. Limitar o jogador a 10 tentativas.
// 2. Criar níveis de dificuldade (1 a 50, 1 a 100, 1 a 1000).
// 3. Perguntar se o jogador quer jogar de novo ao final.

#include <iostream>
#include <random>

int main() {
    // Sorteia o número secreto entre 1 e 100
    std::random_device gerador;
    std::mt19937 motor(gerador());
    std::uniform_int_distribution<int> sorteio(1, 100);
    int secreto = sorteio(motor);

    int palpite = 0;
    int tentativas = 0;

    std::cout << "=== Jogo da Adivinhação ===\n";
    std::cout << "Pensei em um número de 1 a 100. Tente adivinhar!\n\n";

    while (palpite != secreto) {
        std::cout << "Seu palpite: ";
        std::cin >> palpite;
        tentativas++;

        if (palpite < secreto) {
            std::cout << "O número secreto é MAIOR. ⬆️\n";
        } else if (palpite > secreto) {
            std::cout << "O número secreto é MENOR. ⬇️\n";
        }
    }

    std::cout << "\nVocê acertou! O número era " << secreto << ". 🎉\n";
    std::cout << "Tentativas: " << tentativas << "\n";

    return 0;
}
