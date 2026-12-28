// Gerenciador de tarefas
// ======================
// Pequeno projeto em C++ para aulas de programação.
//
// O programa cadastra tarefas com prioridade (alta, média ou
// baixa), marca como concluídas e mostra o que falta fazer.
//
// Conceitos trabalhados:
// - struct com descrição, prioridade e situação
// - ordenar por prioridade com sort
// - filtrar tarefas pendentes e concluídas
// - menu com validação de opções
//
// Como compilar e executar:
//   g++ gerenciador-de-tarefas.cpp -o tarefas
//   ./tarefas
//
// Desafios para os alunos:
// 1. Apagar tarefas concluídas de uma vez.
// 2. Mostrar a porcentagem de tarefas feitas.
// 3. Salvar as tarefas em arquivo.

#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Tarefa {
    std::string descricao;
    int prioridade;  // 1 = alta, 2 = média, 3 = baixa
    bool concluida = false;
};

std::string nomePrioridade(int prioridade) {
    if (prioridade == 1) return "alta";
    if (prioridade == 2) return "média";
    return "baixa";
}

void listar(const std::vector<Tarefa>& tarefas, bool soPendentes) {
    bool mostrou = false;
    for (size_t i = 0; i < tarefas.size(); i++) {
        if (soPendentes && tarefas[i].concluida) continue;
        std::cout << i + 1 << " - [" << (tarefas[i].concluida ? "x" : " ")
                  << "] " << tarefas[i].descricao
                  << " (prioridade " << nomePrioridade(tarefas[i].prioridade)
                  << ")\n";
        mostrou = true;
    }
    if (!mostrou) std::cout << "Nenhuma tarefa para mostrar.\n";
}

int main() {
    std::vector<Tarefa> tarefas;
    int opcao = -1;

    std::cout << "=== Gerenciador de Tarefas ===\n";
    std::cout << "(use descrições sem espaço, ex.: EstudarCpp)\n";

    while (opcao != 0) {
        std::cout << "\n1 - Adicionar tarefa\n";
        std::cout << "2 - Listar todas\n";
        std::cout << "3 - Listar pendentes (por prioridade)\n";
        std::cout << "4 - Marcar como concluída\n";
        std::cout << "0 - Sair\n";
        std::cout << "Escolha uma opção: ";
        if (!(std::cin >> opcao)) break;

        if (opcao == 1) {
            Tarefa tarefa;
            std::cout << "Descrição: ";
            std::cin >> tarefa.descricao;
            std::cout << "Prioridade (1=alta, 2=média, 3=baixa): ";
            std::cin >> tarefa.prioridade;
            if (tarefa.prioridade < 1 || tarefa.prioridade > 3) {
                std::cout << "Prioridade inválida.\n";
                continue;
            }
            tarefas.push_back(tarefa);
            std::cout << "Tarefa adicionada!\n";
        } else if (opcao == 2) {
            listar(tarefas, false);
        } else if (opcao == 3) {
            std::vector<Tarefa> ordenadas = tarefas;
            std::sort(ordenadas.begin(), ordenadas.end(),
                      [](const Tarefa& a, const Tarefa& b) {
                          return a.prioridade < b.prioridade;
                      });
            listar(ordenadas, true);
        } else if (opcao == 4) {
            listar(tarefas, false);
            if (!tarefas.empty()) {
                size_t numero;
                std::cout << "Número da tarefa concluída: ";
                std::cin >> numero;
                if (numero >= 1 && numero <= tarefas.size()) {
                    tarefas[numero - 1].concluida = true;
                    std::cout << "Tarefa concluída! ✅\n";
                } else {
                    std::cout << "Número inválido.\n";
                }
            }
        } else if (opcao != 0) {
            std::cout << "Opção inválida.\n";
        }
    }

    std::cout << "Até logo! 👋\n";
    return 0;
}
