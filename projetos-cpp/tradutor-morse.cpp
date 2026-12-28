// Tradutor de código Morse
// ========================
// Pequeno projeto em C++ para aulas de programação.
//
// O programa traduz texto para código Morse e código Morse
// de volta para texto, usando uma tabela de letras e números.
//
// Conceitos trabalhados:
// - tabela de consulta com map (chave -> valor)
// - percorrer caracteres de uma string
// - separar palavras do Morse por espaços
// - converter maiúsculas e minúsculas
//
// Como compilar e executar:
//   g++ tradutor-morse.cpp -o morse
//   ./morse
//
// Desafios para os alunos:
// 1. Adicionar sinais de pontuação (., ?, !).
// 2. Tocar os sons do Morse com beeps.
// 3. Traduzir frases com várias palavras.

#include <cctype>
#include <iostream>
#include <map>
#include <sstream>
#include <string>

std::map<char, std::string> tabela() {
    return {
        {'A', ".-"}, {'B', "-..."}, {'C', "-.-."}, {'D', "-.."},
        {'E', "."}, {'F', "..-."}, {'G', "--."}, {'H', "...."},
        {'I', ".."}, {'J', ".---"}, {'K', "-.-"}, {'L', ".-.."},
        {'M', "--"}, {'N', "-."}, {'O', "---"}, {'P', ".--."},
        {'Q', "--.-"}, {'R', ".-."}, {'S', "..."}, {'T', "-"},
        {'U', "..-"}, {'V', "...-"}, {'W', ".--"}, {'X', "-..-"},
        {'Y', "-.--"}, {'Z', "--.."},
        {'0', "-----"}, {'1', ".----"}, {'2', "..---"}, {'3', "...--"},
        {'4', "....-"}, {'5', "....."}, {'6', "-...."}, {'7', "--..."},
        {'8', "---.."}, {'9', "----."},
    };
}

int main() {
    auto morse = tabela();
    std::map<std::string, char> inverso;
    for (const auto& par : morse) inverso[par.second] = par.first;

    int opcao = -1;
    std::cout << "=== Tradutor de Código Morse ===\n";

    while (opcao != 0) {
        std::cout << "\n1 - Texto para Morse\n";
        std::cout << "2 - Morse para texto\n";
        std::cout << "0 - Sair\n";
        std::cout << "Escolha uma opção: ";
        if (!(std::cin >> opcao)) break;
        std::cin.ignore();

        if (opcao == 1) {
            std::string texto;
            std::cout << "Digite o texto: ";
            std::getline(std::cin, texto);
            std::cout << "Morse: ";
            for (char c : texto) {
                char letra = static_cast<char>(std::toupper(c));
                if (letra == ' ') {
                    std::cout << "/ ";
                } else if (morse.count(letra)) {
                    std::cout << morse[letra] << " ";
                }
            }
            std::cout << "\n";
        } else if (opcao == 2) {
            std::string linha, codigo;
            std::cout << "Digite o Morse (letras separadas por espaço): ";
            std::getline(std::cin, linha);
            std::stringstream fluxo(linha);
            std::cout << "Texto: ";
            while (fluxo >> codigo) {
                if (codigo == "/") {
                    std::cout << " ";
                } else if (inverso.count(codigo)) {
                    std::cout << inverso[codigo];
                } else {
                    std::cout << "?";
                }
            }
            std::cout << "\n";
        } else if (opcao != 0) {
            std::cout << "Opção inválida.\n";
        }
    }

    std::cout << "Até logo! 👋\n";
    return 0;
}
