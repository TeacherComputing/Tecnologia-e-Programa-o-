// Cadastro de alunos
// ==================
// Pequeno projeto em C++ para aulas de programação.
//
// O programa cadastra alunos (nome e nota), mostra a lista,
// calcula a média da turma e informa a maior nota.
//
// Conceitos trabalhados:
// - struct para agrupar dados de um aluno
// - vector para guardar vários alunos
// - laços de repetição e soma para a média
// - encontrar o maior valor de uma lista
//
// Como compilar e executar:
//   g++ cadastro-de-alunos.cpp -o cadastro
//   ./cadastro
//
// Desafios para os alunos:
// 1. Mostrar também a menor nota e quem tirou.
// 2. Contar quantos alunos foram aprovados (nota >= 7).
// 3. Ordenar a lista da maior para a menor nota.

#include <iostream>
#include <string>
#include <vector>

struct Aluno {
    std::string nome;
    double nota;
};

int main() {
    std::vector<Aluno> turma;
    int quantidade;

    std::cout << "=== Cadastro de Alunos ===\n";
    std::cout << "Quantos alunos deseja cadastrar? ";
    std::cin >> quantidade;

    for (int i = 0; i < quantidade; i++) {
        Aluno aluno;
        std::cout << "\nAluno " << i + 1 << "\n";
        std::cout << "Nome: ";
        std::cin >> aluno.nome;
        std::cout << "Nota (0 a 10): ";
        std::cin >> aluno.nota;
        turma.push_back(aluno);
    }

    double soma = 0;
    Aluno maiorNota = turma[0];

    std::cout << "\n--- Turma cadastrada ---\n";
    for (const Aluno& aluno : turma) {
        std::cout << aluno.nome << ": " << aluno.nota << "\n";
        soma += aluno.nota;
        if (aluno.nota > maiorNota.nota) {
            maiorNota = aluno;
        }
    }

    std::cout << "\nMédia da turma: " << soma / turma.size() << "\n";
    std::cout << "Maior nota: " << maiorNota.nome
              << " (" << maiorNota.nota << ")\n";

    return 0;
}
