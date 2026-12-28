// Biblioteca
// ==========
// Pequeno projeto em C++ para aulas de programação.
//
// O programa cadastra livros, registra empréstimos e devoluções
// e mostra quais estão disponíveis ou emprestados.
//
// Conceitos trabalhados:
// - struct com título, autor e situação do livro
// - campo bool para saber se está emprestado
// - busca por título no vector
// - regras: não emprestar livro já emprestado
//
// Como compilar e executar:
//   g++ biblioteca.cpp -o biblioteca
//   ./biblioteca
//
// Desafios para os alunos:
// 1. Guardar o nome de quem pegou o livro emprestado.
// 2. Buscar livros pelo autor.
// 3. Contar quantos livros estão emprestados.

#include <iostream>
#include <string>
#include <vector>

struct Livro {
    std::string titulo;
    std::string autor;
    bool emprestado = false;
};

int buscar(const std::vector<Livro>& livros, const std::string& titulo) {
    for (size_t i = 0; i < livros.size(); i++) {
        if (livros[i].titulo == titulo) return static_cast<int>(i);
    }
    return -1;
}

int main() {
    std::vector<Livro> livros;
    int opcao = -1;

    std::cout << "=== Biblioteca ===\n";
    std::cout << "(use títulos sem espaço, ex.: DomCasmurro)\n";

    while (opcao != 0) {
        std::cout << "\n1 - Cadastrar livro\n";
        std::cout << "2 - Listar livros\n";
        std::cout << "3 - Emprestar livro\n";
        std::cout << "4 - Devolver livro\n";
        std::cout << "0 - Sair\n";
        std::cout << "Escolha uma opção: ";
        if (!(std::cin >> opcao)) break;

        if (opcao == 1) {
            Livro livro;
            std::cout << "Título: ";
            std::cin >> livro.titulo;
            std::cout << "Autor: ";
            std::cin >> livro.autor;
            livros.push_back(livro);
            std::cout << "Livro cadastrado!\n";
        } else if (opcao == 2) {
            if (livros.empty()) std::cout << "Nenhum livro cadastrado.\n";
            for (const Livro& livro : livros) {
                std::cout << livro.titulo << " (" << livro.autor << ") - "
                          << (livro.emprestado ? "emprestado" : "disponível")
                          << "\n";
            }
        } else if (opcao == 3 || opcao == 4) {
            std::string titulo;
            std::cout << "Título do livro: ";
            std::cin >> titulo;
            int i = buscar(livros, titulo);
            if (i == -1) {
                std::cout << "Livro não encontrado.\n";
            } else if (opcao == 3 && livros[i].emprestado) {
                std::cout << "Esse livro já está emprestado.\n";
            } else if (opcao == 4 && !livros[i].emprestado) {
                std::cout << "Esse livro não está emprestado.\n";
            } else {
                livros[i].emprestado = (opcao == 3);
                std::cout << (opcao == 3 ? "Empréstimo registrado. Boa leitura! 📚\n"
                                         : "Devolução registrada. Obrigado!\n");
            }
        } else if (opcao != 0) {
            std::cout << "Opção inválida.\n";
        }
    }

    std::cout << "Até logo! 👋\n";
    return 0;
}
