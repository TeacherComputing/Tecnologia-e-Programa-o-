// Batalha naval simples
// =====================
// Pequeno projeto em C++ para aulas de programação.
//
// Um navio de 3 casas está escondido num tabuleiro 5x5.
// O jogador atira informando linha e coluna até afundar o navio.
//
// Conceitos trabalhados:
// - matriz para o tabuleiro
// - posição aleatória com <random>
// - marcar acertos, erros e tiros repetidos
// - contador de tentativas
//
// Como compilar e executar:
//   g++ batalha-naval.cpp -o batalha
//   ./batalha
//
// Desafios para os alunos:
// 1. Esconder mais de um navio.
// 2. Navio na vertical ou na horizontal (sorteado).
// 3. Limitar o número de tiros.

#include <iostream>
#include <random>

int main() {
    const int TAMANHO = 5;
    const int NAVIO = 3;
    char tabuleiro[TAMANHO][TAMANHO];
    bool navio[TAMANHO][TAMANHO] = {};

    for (int i = 0; i < TAMANHO; i++)
        for (int j = 0; j < TAMANHO; j++)
            tabuleiro[i][j] = '~';

    // Sorteia a posição do navio (horizontal, 3 casas seguidas)
    std::random_device rd;
    std::mt19937 gerador(rd());
    std::uniform_int_distribution<int> sorteioLinha(0, TAMANHO - 1);
    std::uniform_int_distribution<int> sorteioColuna(0, TAMANHO - NAVIO);
    int linhaNavio = sorteioLinha(gerador);
    int colunaNavio = sorteioColuna(gerador);
    for (int k = 0; k < NAVIO; k++) {
        navio[linhaNavio][colunaNavio + k] = true;
    }

    std::cout << "=== Batalha Naval ===\n";
    std::cout << "Um navio de " << NAVIO << " casas está escondido.\n";
    std::cout << "Atire informando linha e coluna (1 a " << TAMANHO << ").\n";

    int acertos = 0;
    int tiros = 0;

    while (acertos < NAVIO) {
        std::cout << "\n   1 2 3 4 5\n";
        for (int i = 0; i < TAMANHO; i++) {
            std::cout << i + 1 << "  ";
            for (int j = 0; j < TAMANHO; j++) {
                std::cout << tabuleiro[i][j] << " ";
            }
            std::cout << "\n";
        }

        int linha, coluna;
        std::cout << "Linha: ";
        if (!(std::cin >> linha)) return 0;
        std::cout << "Coluna: ";
        if (!(std::cin >> coluna)) return 0;

        if (linha < 1 || linha > TAMANHO || coluna < 1 || coluna > TAMANHO) {
            std::cout << "Fora do tabuleiro!\n";
            continue;
        }
        linha--;
        coluna--;

        if (tabuleiro[linha][coluna] != '~') {
            std::cout << "Você já atirou aí.\n";
            continue;
        }

        tiros++;
        if (navio[linha][coluna]) {
            tabuleiro[linha][coluna] = 'X';
            acertos++;
            std::cout << "Acertou! 💥 (" << acertos << "/" << NAVIO << ")\n";
        } else {
            tabuleiro[linha][coluna] = '.';
            std::cout << "Água...\n";
        }
    }

    std::cout << "\nNavio afundado em " << tiros << " tiros! 🚢🎉\n";
    return 0;
}
