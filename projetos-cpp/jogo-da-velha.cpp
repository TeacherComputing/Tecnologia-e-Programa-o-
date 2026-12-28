// Jogo da velha
// =============
// Pequeno projeto em C++ para aulas de programação.
//
// Dois jogadores se revezam marcando X e O num tabuleiro 3x3.
// Vence quem completar uma linha, coluna ou diagonal.
//
// Conceitos trabalhados:
// - matriz (array de duas dimensões) para o tabuleiro
// - laços aninhados para desenhar e conferir
// - função que verifica se alguém venceu
// - validação de jogada (posição livre e dentro do tabuleiro)
//
// Como compilar e executar:
//   g++ jogo-da-velha.cpp -o velha
//   ./velha
//
// Desafios para os alunos:
// 1. Fazer o computador jogar sozinho (jogada aleatória).
// 2. Contar o placar de várias partidas seguidas.
// 3. Impedir que o computador perca (estratégia).

#include <iostream>

void desenhar(char t[3][3]) {
    std::cout << "\n";
    for (int i = 0; i < 3; i++) {
        std::cout << " " << t[i][0] << " | " << t[i][1]
                  << " | " << t[i][2] << "\n";
        if (i < 2) std::cout << "---+---+---\n";
    }
    std::cout << "\n";
}

bool venceu(char t[3][3], char jogador) {
    for (int i = 0; i < 3; i++) {
        if (t[i][0] == jogador && t[i][1] == jogador && t[i][2] == jogador)
            return true;
        if (t[0][i] == jogador && t[1][i] == jogador && t[2][i] == jogador)
            return true;
    }
    if (t[0][0] == jogador && t[1][1] == jogador && t[2][2] == jogador)
        return true;
    if (t[0][2] == jogador && t[1][1] == jogador && t[2][0] == jogador)
        return true;
    return false;
}

int main() {
    char tabuleiro[3][3] = {{'1', '2', '3'}, {'4', '5', '6'}, {'7', '8', '9'}};
    char jogador = 'X';

    std::cout << "=== Jogo da Velha ===\n";
    std::cout << "Digite o número da casa para jogar.\n";

    for (int jogada = 0; jogada < 9; jogada++) {
        desenhar(tabuleiro);
        int casa;
        std::cout << "Vez do jogador " << jogador << ": ";
        if (!(std::cin >> casa)) return 0;

        int linha = (casa - 1) / 3;
        int coluna = (casa - 1) % 3;
        if (casa < 1 || casa > 9 ||
            tabuleiro[linha][coluna] == 'X' ||
            tabuleiro[linha][coluna] == 'O') {
            std::cout << "Jogada inválida, tente outra casa.\n";
            jogada--;
            continue;
        }

        tabuleiro[linha][coluna] = jogador;

        if (venceu(tabuleiro, jogador)) {
            desenhar(tabuleiro);
            std::cout << "Jogador " << jogador << " venceu! 🎉\n";
            return 0;
        }
        jogador = (jogador == 'X') ? 'O' : 'X';
    }

    desenhar(tabuleiro);
    std::cout << "Deu velha! Empate.\n";
    return 0;
}
