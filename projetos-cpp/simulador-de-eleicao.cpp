// Simulador de eleição
// ====================
// Pequeno projeto em C++ para aulas de programação.
//
// O programa cadastra candidatos, recebe votos um a um (como numa
// urna) e no final faz a apuração com porcentagens e o vencedor.
//
// Conceitos trabalhados:
// - struct com nome e contador de votos
// - laço de votação até digitar o código de encerrar
// - porcentagem de cada candidato
// - encontrar o mais votado e tratar empate
//
// Como compilar e executar:
//   g++ simulador-de-eleicao.cpp -o eleicao
//   ./eleicao
//
// Desafios para os alunos:
// 1. Permitir voto em branco e voto nulo.
// 2. Mostrar um gráfico de barras com asteriscos.
// 3. Fazer segundo turno entre os dois mais votados.

#include <iomanip>
#include <iostream>
#include <string>
#include <vector>

struct Candidato {
    std::string nome;
    int votos = 0;
};

int main() {
    int quantidade;
    std::vector<Candidato> candidatos;

    std::cout << "=== Simulador de Eleição ===\n";
    std::cout << "Quantos candidatos? ";
    if (!(std::cin >> quantidade) || quantidade < 2) {
        std::cout << "É preciso pelo menos 2 candidatos.\n";
        return 0;
    }

    for (int i = 0; i < quantidade; i++) {
        Candidato c;
        std::cout << "Nome do candidato " << i + 1 << ": ";
        std::cin >> c.nome;
        candidatos.push_back(c);
    }

    std::cout << "\n--- Votação aberta! ---\n";
    for (size_t i = 0; i < candidatos.size(); i++) {
        std::cout << i + 1 << " - " << candidatos[i].nome << "\n";
    }
    std::cout << "Digite o número do candidato ou 0 para encerrar.\n";

    int totalVotos = 0;
    int voto;
    while (true) {
        std::cout << "Voto: ";
        if (!(std::cin >> voto)) break;
        if (voto == 0) break;
        if (voto < 1 || voto > static_cast<int>(candidatos.size())) {
            std::cout << "Voto inválido.\n";
            continue;
        }
        candidatos[voto - 1].votos++;
        totalVotos++;
        std::cout << "Voto registrado. ✅\n";
    }

    std::cout << "\n--- Apuração ---\n";
    if (totalVotos == 0) {
        std::cout << "Nenhum voto registrado.\n";
        return 0;
    }

    std::cout << std::fixed << std::setprecision(1);
    int maior = 0;
    for (const Candidato& c : candidatos) {
        double porcentagem = 100.0 * c.votos / totalVotos;
        std::cout << c.nome << ": " << c.votos << " voto(s) ("
                  << porcentagem << "%)\n";
        if (c.votos > maior) maior = c.votos;
    }

    int empatados = 0;
    std::string vencedor;
    for (const Candidato& c : candidatos) {
        if (c.votos == maior) {
            empatados++;
            vencedor = c.nome;
        }
    }

    if (empatados == 1) {
        std::cout << "Vencedor: " << vencedor << " 🏆\n";
    } else {
        std::cout << "Empate entre " << empatados << " candidatos!\n";
    }

    return 0;
}
