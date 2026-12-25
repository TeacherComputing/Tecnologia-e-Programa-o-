# Pequenos projetos de programação

Projetos curtos e comentados em **Python**, **JavaScript** e **C++**,
pensados para aulas de programação com alunos do ensino médio. Cada
arquivo traz, no início, os conceitos trabalhados e desafios para os
alunos continuarem.

## Python 🐍

| Projeto | O que faz | Conceitos |
| --- | --- | --- |
| [calculadora-de-medias.py](../projetos-python/calculadora-de-medias.py) | Calcula a média dos 4 bimestres e mostra a situação do aluno | `input`, listas, `if/elif/else`, f-strings |
| [gerador-de-senhas.py](../projetos-python/gerador-de-senhas.py) | Gera senhas seguras com letras, números e símbolos | módulos `secrets` e `string`, funções |
| [conversor-de-temperaturas.py](../projetos-python/conversor-de-temperaturas.py) | Converte entre Celsius, Fahrenheit e Kelvin | funções, menu com `while`, fórmulas |
| [quiz-de-informatica.py](../projetos-python/quiz-de-informatica.py) | Perguntas de múltipla escolha com pontuação final | listas de dicionários, `enumerate`, contadores |
| [contador-de-vogais-e-palavras.py](../projetos-python/contador-de-vogais-e-palavras.py) | Analisa um texto: palavras, vogais e consoantes | strings, laço `for`, `split()` |
| [conversor-de-moedas.py](../projetos-python/conversor-de-moedas.py) | Converte entre real, dólar e euro com a cotação do dia | funções, menu com `while`, formatação de valores |
| [organizador-de-tarefas.py](../projetos-python/organizador-de-tarefas.py) | Cadastra e conclui tarefas, salvando em arquivo de texto | lista de dicionários, leitura/escrita de arquivo, funções |

Para executar um projeto em Python:

```bash
python3 calculadora-de-medias.py
```

## JavaScript 🌐

Projetos em páginas HTML: é só abrir o arquivo no navegador,
sem instalar nada.

| Projeto | O que faz | Conceitos |
| --- | --- | --- |
| [calculadora-de-imc.html](../projetos-javascript/calculadora-de-imc.html) | Calcula o IMC a partir de peso e altura | campos da página, `Number()`, decisões |
| [relogio-digital.html](../projetos-javascript/relogio-digital.html) | Relógio que atualiza a cada segundo, com saudação | `Date`, `setInterval`, `padStart` |
| [pedra-papel-tesoura.html](../projetos-javascript/pedra-papel-tesoura.html) | Jogo contra o computador, com placar | `Math.random()`, cliques, lógica de vitória |
| [calculadora-simples.html](../projetos-javascript/calculadora-simples.html) | Calculadora com botões e visor | cliques, variáveis, decisões |
| [gerador-de-senhas.html](../projetos-javascript/gerador-de-senhas.html) | Gera senha aleatória do tamanho escolhido | `Math.random()`, laço `for`, copiar texto |
| [lista-de-tarefas.html](../projetos-javascript/lista-de-tarefas.html) | Adicionar, concluir e apagar tarefas na página | listas, `createElement`, eventos |

## C++ ⚙️

| Projeto | O que faz | Conceitos |
| --- | --- | --- |
| [tabuada.cpp](../projetos-cpp/tabuada.cpp) | Mostra a tabuada de um número e faz um mini-desafio | `cin/cout`, laço `for`, `if/else` |
| [jogo-da-adivinhacao.cpp](../projetos-cpp/jogo-da-adivinhacao.cpp) | Jogo de adivinhar um número de 1 a 100 | `<random>`, laço `while`, decisões |
| [cadastro-de-alunos.cpp](../projetos-cpp/cadastro-de-alunos.cpp) | Cadastra alunos, média da turma e maior nota | `struct`, `vector`, laços |
| [calculadora-simples.cpp](../projetos-cpp/calculadora-simples.cpp) | Quatro operações básicas com menu | funções, `switch`, divisão por zero |
| [verificador-de-numero-primo.cpp](../projetos-cpp/verificador-de-numero-primo.cpp) | Testa se um número é primo e lista os primos até 100 | função `bool`, operador `%`, laços aninhados |

Para compilar e executar um projeto em C++:

```bash
g++ tabuada.cpp -o tabuada
./tabuada
```

## Como usar em aula

1. Mostre o programa funcionando antes de mostrar o código.
2. Leia o código com a turma, trecho por trecho.
3. Peça para os alunos resolverem um dos desafios no final de cada arquivo.
4. Compare as soluções: quase sempre há mais de um jeito certo.
