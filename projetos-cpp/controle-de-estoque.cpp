// Controle de estoque
// ===================
// Pequeno projeto em C++ para aulas de programação.
//
// O programa cadastra produtos (nome, preço e quantidade),
// registra entradas e saídas e avisa quando o estoque está baixo.
//
// Conceitos trabalhados:
// - struct com nome, preço e quantidade
// - vector e busca por nome
// - atualizar valores de um item da lista
// - validação para não deixar o estoque ficar negativo
// - formatação de dinheiro com iomanip
//
// Como compilar e executar:
//   g++ controle-de-estoque.cpp -o estoque
//   ./estoque
//
// Desafios para os alunos:
// 1. Mostrar o valor total guardado no estoque.
// 2. Permitir mudar o preço de um produto.
// 3. Listar só os produtos com estoque baixo.

#include <iomanip>
#include <iostream>
#include <string>
#include <vector>

struct Produto {
    std::string nome;
    double preco;
    int quantidade;
};

int buscar(const std::vector<Produto>& estoque, const std::string& nome) {
    for (size_t i = 0; i < estoque.size(); i++) {
        if (estoque[i].nome == nome) return static_cast<int>(i);
    }
    return -1;
}

int main() {
    std::vector<Produto> estoque;
    int opcao = -1;

    std::cout << std::fixed << std::setprecision(2);
    std::cout << "=== Controle de Estoque ===\n";

    while (opcao != 0) {
        std::cout << "\n1 - Cadastrar produto\n";
        std::cout << "2 - Listar produtos\n";
        std::cout << "3 - Entrada de mercadoria\n";
        std::cout << "4 - Saída (venda)\n";
        std::cout << "0 - Sair\n";
        std::cout << "Escolha uma opção: ";
        if (!(std::cin >> opcao)) break;

        if (opcao == 1) {
            Produto p;
            std::cout << "Nome do produto: ";
            std::cin >> p.nome;
            if (buscar(estoque, p.nome) != -1) {
                std::cout << "Produto já cadastrado.\n";
                continue;
            }
            std::cout << "Preço (R$): ";
            std::cin >> p.preco;
            std::cout << "Quantidade inicial: ";
            std::cin >> p.quantidade;
            if (p.preco < 0 || p.quantidade < 0) {
                std::cout << "Valores não podem ser negativos.\n";
                continue;
            }
            estoque.push_back(p);
            std::cout << "Produto cadastrado!\n";
        } else if (opcao == 2) {
            if (estoque.empty()) std::cout << "Estoque vazio.\n";
            for (const Produto& p : estoque) {
                std::cout << p.nome << " | R$ " << p.preco
                          << " | qtd: " << p.quantidade;
                if (p.quantidade <= 3) std::cout << "  ⚠️ estoque baixo!";
                std::cout << "\n";
            }
        } else if (opcao == 3 || opcao == 4) {
            std::string nome;
            int qtd;
            std::cout << "Nome do produto: ";
            std::cin >> nome;
            int i = buscar(estoque, nome);
            if (i == -1) {
                std::cout << "Produto não encontrado.\n";
                continue;
            }
            std::cout << "Quantidade: ";
            std::cin >> qtd;
            if (qtd <= 0) {
                std::cout << "Quantidade deve ser positiva.\n";
            } else if (opcao == 3) {
                estoque[i].quantidade += qtd;
                std::cout << "Novo estoque de " << nome << ": "
                          << estoque[i].quantidade << "\n";
            } else if (qtd > estoque[i].quantidade) {
                std::cout << "Estoque insuficiente para essa venda.\n";
            } else {
                estoque[i].quantidade -= qtd;
                std::cout << "Venda registrada. Restam "
                          << estoque[i].quantidade << " unidades.\n";
            }
        } else if (opcao != 0) {
            std::cout << "Opção inválida.\n";
        }
    }

    std::cout << "Até logo! 👋\n";
    return 0;
}
