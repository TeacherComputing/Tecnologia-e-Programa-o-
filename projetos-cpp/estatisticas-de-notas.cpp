// Estatísticas de notas
// =====================
// Pequeno projeto em C++ para aulas de programação.
//
// O programa recebe as notas de uma turma e calcula média,
// mediana, maior nota, menor nota e quantos foram aprovados.
//
// Conceitos trabalhados:
// - vector de números e ordenação com sort
// - mediana: o valor do meio da lista ordenada
// - contadores e soma em laço
// - validação de nota entre 0 e 10
//
// Como compilar e executar:
//   g++ estatisticas-de-notas.cpp -o estatisticas
//   ./estatisticas
//
// Desafios para os alunos:
// 1. Mostrar a porcentagem de aprovados.
// 2. Calcular também a moda (nota que mais se repete).
// 3. Separar as notas em faixas (0-5, 5-7, 7-10).

#include <algorithm>
#include <iomanip>
#include <iostream>
#include <vector>

int main() {
    int quantidade;
    std::vector<double> notas;

    std::cout << "=== Estatísticas de Notas ===\n";
    std::cout << "Quantas notas deseja digitar? ";
    if (!(std::cin >> quantidade) || quantidade <= 0) {
        std::cout << "Quantidade inválida.\n";
        return 0;
    }

    for (int i = 0; i < quantidade; i++) {
        double nota;
        std::cout << "Nota " << i + 1 << " (0 a 10): ";
        std::cin >> nota;
        if (nota < 0 || nota > 10) {
            std::cout << "Nota inválida, digite de novo.\n";
            i--;
            continue;
        }
        notas.push_back(nota);
    }

    std::sort(notas.begin(), notas.end());

    double soma = 0;
    int aprovados = 0;
    for (double nota : notas) {
        soma += nota;
        if (nota >= 7) aprovados++;
    }

    double mediana;
    size_t meio = notas.size() / 2;
    if (notas.size() % 2 == 1) {
        mediana = notas[meio];
    } else {
        mediana = (notas[meio - 1] + notas[meio]) / 2;
    }

    std::cout << std::fixed << std::setprecision(2);
    std::cout << "\n--- Resultado ---\n";
    std::cout << "Média: " << soma / notas.size() << "\n";
    std::cout << "Mediana: " << mediana << "\n";
    std::cout << "Maior nota: " << notas.back() << "\n";
    std::cout << "Menor nota: " << notas.front() << "\n";
    std::cout << "Aprovados (nota >= 7): " << aprovados
              << " de " << notas.size() << "\n";

    return 0;
}
