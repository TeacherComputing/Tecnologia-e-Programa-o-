// Caixa de loja
// =============
// Pequeno projeto em C++ para aulas de programação.
//
// O programa monta um carrinho de compras, aplica desconto
// conforme o valor, recebe o pagamento e calcula o troco.
//
// Conceitos trabalhados:
// - struct e vector para os itens do carrinho
// - soma de subtotais (preço x quantidade)
// - desconto por faixa de valor com if/else
// - validação do pagamento e cálculo do troco
//
// Como compilar e executar:
//   g++ caixa-de-loja.cpp -o caixa
//   ./caixa
//
// Desafios para os alunos:
// 1. Permitir remover um item do carrinho.
// 2. Aceitar pagamento no cartão com parcelas.
// 3. Mostrar o troco em notas e moedas.

#include <iomanip>
#include <iostream>
#include <string>
#include <vector>

struct Item {
    std::string nome;
    double preco;
    int quantidade;
};

int main() {
    std::vector<Item> carrinho;
    std::string nome;

    std::cout << std::fixed << std::setprecision(2);
    std::cout << "=== Caixa de Loja ===\n";
    std::cout << "Digite os itens. Para fechar a compra, digite: fim\n";

    while (true) {
        std::cout << "\nNome do item (ou fim): ";
        if (!(std::cin >> nome)) break;
        if (nome == "fim") break;

        Item item;
        item.nome = nome;
        std::cout << "Preço (R$): ";
        std::cin >> item.preco;
        std::cout << "Quantidade: ";
        std::cin >> item.quantidade;
        if (item.preco <= 0 || item.quantidade <= 0) {
            std::cout << "Preço e quantidade devem ser positivos.\n";
            continue;
        }
        carrinho.push_back(item);
    }

    if (carrinho.empty()) {
        std::cout << "Carrinho vazio. Nenhuma compra registrada.\n";
        return 0;
    }

    double subtotal = 0;
    std::cout << "\n--- Recibo ---\n";
    for (const Item& item : carrinho) {
        double total = item.preco * item.quantidade;
        subtotal += total;
        std::cout << item.nome << " x" << item.quantidade
                  << " = R$ " << total << "\n";
    }

    double desconto = 0;
    if (subtotal >= 200) desconto = subtotal * 0.10;
    else if (subtotal >= 100) desconto = subtotal * 0.05;

    double total = subtotal - desconto;
    std::cout << "Subtotal: R$ " << subtotal << "\n";
    std::cout << "Desconto: R$ " << desconto << "\n";
    std::cout << "Total a pagar: R$ " << total << "\n";

    double pagamento;
    std::cout << "Valor pago (R$): ";
    std::cin >> pagamento;
    if (pagamento < total) {
        std::cout << "Pagamento insuficiente. Faltam R$ "
                  << total - pagamento << "\n";
    } else {
        std::cout << "Troco: R$ " << pagamento - total << "\n";
        std::cout << "Obrigado pela compra! 🛒\n";
    }

    return 0;
}
