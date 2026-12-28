// Conversor de unidades
// =====================
// Pequeno projeto em C++ para aulas de programação.
//
// O programa converte comprimento, peso e temperatura usando
// um menu com submenus para cada tipo de medida.
//
// Conceitos trabalhados:
// - funções de conversão separadas
// - menus aninhados com switch
// - fórmulas de conversão e fatores
// - validação de valores negativos onde não faz sentido
//
// Como compilar e executar:
//   g++ conversor-de-unidades.cpp -o conversor
//   ./conversor
//
// Desafios para os alunos:
// 1. Adicionar conversão de velocidade (km/h para m/s).
// 2. Adicionar área (m² para hectares).
// 3. Mostrar a conversão nos dois sentidos de uma vez.

#include <iomanip>
#include <iostream>

int main() {
    int opcao = -1;

    std::cout << std::fixed << std::setprecision(2);
    std::cout << "=== Conversor de Unidades ===\n";

    while (opcao != 0) {
        std::cout << "\n1 - Comprimento (metros <-> quilômetros)\n";
        std::cout << "2 - Peso (quilos <-> gramas)\n";
        std::cout << "3 - Temperatura (Celsius <-> Fahrenheit)\n";
        std::cout << "0 - Sair\n";
        std::cout << "Escolha uma opção: ";
        if (!(std::cin >> opcao)) break;
        if (opcao == 0) break;
        if (opcao < 1 || opcao > 3) {
            std::cout << "Opção inválida.\n";
            continue;
        }

        double valor;
        std::cout << "Digite o valor: ";
        std::cin >> valor;

        switch (opcao) {
            case 1:
                if (valor < 0) {
                    std::cout << "Comprimento não pode ser negativo.\n";
                } else {
                    std::cout << valor << " m = " << valor / 1000 << " km\n";
                    std::cout << valor << " km = " << valor * 1000 << " m\n";
                }
                break;
            case 2:
                if (valor < 0) {
                    std::cout << "Peso não pode ser negativo.\n";
                } else {
                    std::cout << valor << " kg = " << valor * 1000 << " g\n";
                    std::cout << valor << " g = " << valor / 1000 << " kg\n";
                }
                break;
            case 3:
                std::cout << valor << " °C = " << valor * 9 / 5 + 32 << " °F\n";
                std::cout << valor << " °F = " << (valor - 32) * 5 / 9 << " °C\n";
                break;
        }
    }

    std::cout << "Até logo! 👋\n";
    return 0;
}
