// Agenda de contatos
// ==================
// Pequeno projeto em C++ para aulas de programação.
//
// O programa guarda contatos (nome e telefone), permite cadastrar,
// listar, buscar por nome e apagar, usando um menu.
//
// Conceitos trabalhados:
// - struct para agrupar nome e telefone
// - vector para guardar vários contatos
// - busca em lista comparando textos
// - apagar um item do vector com erase
// - menu com laço while e switch
//
// Como compilar e executar:
//   g++ agenda-de-contatos.cpp -o agenda
//   ./agenda
//
// Desafios para os alunos:
// 1. Impedir cadastrar dois contatos com o mesmo nome.
// 2. Mostrar os contatos em ordem alfabética.
// 3. Salvar a agenda em arquivo para não perder ao fechar.

#include <iostream>
#include <string>
#include <vector>

struct Contato {
    std::string nome;
    std::string telefone;
};

void listar(const std::vector<Contato>& agenda) {
    if (agenda.empty()) {
        std::cout << "Agenda vazia.\n";
        return;
    }
    for (size_t i = 0; i < agenda.size(); i++) {
        std::cout << i + 1 << " - " << agenda[i].nome
                  << " | " << agenda[i].telefone << "\n";
    }
}

int main() {
    std::vector<Contato> agenda;
    int opcao = -1;

    std::cout << "=== Agenda de Contatos ===\n";

    while (opcao != 0) {
        std::cout << "\n1 - Cadastrar contato\n";
        std::cout << "2 - Listar contatos\n";
        std::cout << "3 - Buscar por nome\n";
        std::cout << "4 - Apagar contato\n";
        std::cout << "0 - Sair\n";
        std::cout << "Escolha uma opção: ";
        if (!(std::cin >> opcao)) break;

        if (opcao == 1) {
            Contato c;
            std::cout << "Nome: ";
            std::cin >> c.nome;
            std::cout << "Telefone: ";
            std::cin >> c.telefone;
            agenda.push_back(c);
            std::cout << "Contato cadastrado!\n";
        } else if (opcao == 2) {
            listar(agenda);
        } else if (opcao == 3) {
            std::string busca;
            bool achou = false;
            std::cout << "Nome para buscar: ";
            std::cin >> busca;
            for (const Contato& c : agenda) {
                if (c.nome == busca) {
                    std::cout << "Encontrado: " << c.nome
                              << " | " << c.telefone << "\n";
                    achou = true;
                }
            }
            if (!achou) std::cout << "Contato não encontrado.\n";
        } else if (opcao == 4) {
            listar(agenda);
            if (!agenda.empty()) {
                size_t numero;
                std::cout << "Número do contato para apagar: ";
                std::cin >> numero;
                if (numero >= 1 && numero <= agenda.size()) {
                    agenda.erase(agenda.begin() + (numero - 1));
                    std::cout << "Contato apagado.\n";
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
