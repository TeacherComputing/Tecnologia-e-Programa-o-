// Validador de CPF
// ================
// Pequeno projeto em C++ para aulas de programação.
//
// O programa confere se um CPF é válido usando os dois dígitos
// verificadores, do mesmo jeito que os sistemas de verdade fazem.
// É um ótimo exemplo de computação aplicada ao dia a dia.
//
// Conceitos trabalhados:
// - percorrer os caracteres de uma string
// - transformar caractere em número (c - '0')
// - somas ponderadas e resto da divisão (%)
// - rejeitar CPFs com todos os dígitos iguais
//
// Como compilar e executar:
//   g++ validador-de-cpf.cpp -o cpf
//   ./cpf
//
// Desafios para os alunos:
// 1. Aceitar CPF digitado com pontos e traço (000.000.000-00).
// 2. Gerar um CPF válido a partir de 9 dígitos.
// 3. Validar vários CPFs em sequência até digitar "sair".

#include <iostream>
#include <string>

int digitoVerificador(const std::string& cpf, int quantidade) {
    int soma = 0;
    for (int i = 0; i < quantidade; i++) {
        soma += (cpf[i] - '0') * (quantidade + 1 - i);
    }
    int resto = (soma * 10) % 11;
    return (resto == 10) ? 0 : resto;
}

bool cpfValido(const std::string& cpf) {
    if (cpf.size() != 11) return false;
    for (char c : cpf) {
        if (c < '0' || c > '9') return false;
    }
    bool todosIguais = true;
    for (size_t i = 1; i < cpf.size(); i++) {
        if (cpf[i] != cpf[0]) todosIguais = false;
    }
    if (todosIguais) return false;

    if (digitoVerificador(cpf, 9) != cpf[9] - '0') return false;
    if (digitoVerificador(cpf, 10) != cpf[10] - '0') return false;
    return true;
}

int main() {
    std::string cpf;

    std::cout << "=== Validador de CPF ===\n";
    std::cout << "Digite o CPF (só números, 11 dígitos): ";
    if (!(std::cin >> cpf)) return 0;

    if (cpfValido(cpf)) {
        std::cout << "CPF válido! ✅\n";
    } else {
        std::cout << "CPF inválido. ❌\n";
    }

    return 0;
}
