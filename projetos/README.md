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
| [jogo-da-forca.py](../projetos-python/jogo-da-forca.py) | Adivinhar a palavra letra por letra | `random.choice()`, conjunto, `join()` |
| [caixa-eletronico.py](../projetos-python/caixa-eletronico.py) | Saldo, depósito e saque simulados | validação, formatação de dinheiro, menu |
| [sorteador-de-alunos.py](../projetos-python/sorteador-de-alunos.py) | Sorteia alunos sem repetir | lista, `shuffle()`, `pop()` |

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
| [cronometro.html](../projetos-javascript/cronometro.html) | Iniciar, pausar e zerar o tempo | `setInterval`, `padStart` |
| [jogo-da-memoria.html](../projetos-javascript/jogo-da-memoria.html) | Achar os pares de cartas | embaralhar lista, `createElement`, comparação |
| [forca-da-senha.html](../projetos-javascript/forca-da-senha.html) | Mostra se a senha digitada é fraca ou forte | `oninput`, expressões regulares, pontuação |

## C++ ⚙️

| Projeto | O que faz | Conceitos |
| --- | --- | --- |
| [tabuada.cpp](../projetos-cpp/tabuada.cpp) | Mostra a tabuada de um número e faz um mini-desafio | `cin/cout`, laço `for`, `if/else` |
| [jogo-da-adivinhacao.cpp](../projetos-cpp/jogo-da-adivinhacao.cpp) | Jogo de adivinhar um número de 1 a 100 | `<random>`, laço `while`, decisões |
| [cadastro-de-alunos.cpp](../projetos-cpp/cadastro-de-alunos.cpp) | Cadastra alunos, média da turma e maior nota | `struct`, `vector`, laços |
| [calculadora-simples.cpp](../projetos-cpp/calculadora-simples.cpp) | Quatro operações básicas com menu | funções, `switch`, divisão por zero |
| [verificador-de-numero-primo.cpp](../projetos-cpp/verificador-de-numero-primo.cpp) | Testa se um número é primo e lista os primos até 100 | função `bool`, operador `%`, laços aninhados |
| [conversor-binario.cpp](../projetos-cpp/conversor-binario.cpp) | Converte decimal para binário | operador `%`, divisão inteira, `string` |
| [fibonacci.cpp](../projetos-cpp/fibonacci.cpp) | Mostra os termos da sequência de Fibonacci | laço `for`, variáveis que avançam juntas |
| [ordenador-de-numeros.cpp](../projetos-cpp/ordenador-de-numeros.cpp) | Ordena números com o método da bolha | vetor, laços aninhados, troca de valores |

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

## 🗺️ Ordem sugerida para as aulas

Em vez de apresentar os 27 projetos de uma vez, esta é uma trilha do
mais simples ao mais completo **dentro de cada linguagem** — cada uma
continua na sua pasta, sem misturar.

### 📁 projetos-python — 10 projetos

1. [Calculadora de médias](../projetos-python/calculadora-de-medias.py) — variáveis, entrada de dados e média
2. [Contador de vogais/palavras](../projetos-python/contador-de-vogais-e-palavras.py) — texto e repetição
3. [Conversor de temperatura](../projetos-python/conversor-de-temperaturas.py) — fórmula e conversão
4. [Conversor de moedas](../projetos-python/conversor-de-moedas.py) — sugestão de aluno nos comentários
5. [Sorteador de alunos](../projetos-python/sorteador-de-alunos.py) — listas e sorteio, útil na própria sala
6. [Quiz de computação](../projetos-python/quiz-de-informatica.py) — perguntas, respostas e pontuação
7. [Gerador de senha segura](../projetos-python/gerador-de-senhas.py) — aleatoriedade com propósito
8. [Jogo da forca](../projetos-python/jogo-da-forca.py) — laços, condições e estado do jogo
9. [Simulador de caixa eletrônico](../projetos-python/caixa-eletronico.py) — saldo, saque, depósito e regras
10. [Organizador de tarefas](../projetos-python/organizador-de-tarefas.py) — sugestão de aluno; salva em arquivo e continua depois

### 📁 projetos-javascript — 9 projetos

1. [Calculadora simples](../projetos-javascript/calculadora-simples.html) — botões e operações na página
2. [Calculadora de IMC](../projetos-javascript/calculadora-de-imc.html) — fórmula aplicada a um caso real
3. [Relógio digital](../projetos-javascript/relogio-digital.html) — tempo atualizando na tela
4. [Cronômetro](../projetos-javascript/cronometro.html) — iniciar, pausar e zerar
5. [Pedra, papel e tesoura](../projetos-javascript/pedra-papel-tesoura.html) — escolha do computador e placar
6. [Gerador de senhas](../projetos-javascript/gerador-de-senhas.html) — aleatoriedade no navegador
7. [Verificador de força de senha](../projetos-javascript/forca-da-senha.html) — regras e retorno visual
8. [Lista de tarefas](../projetos-javascript/lista-de-tarefas.html) — adicionar, concluir e remover itens
9. [Jogo da memória](../projetos-javascript/jogo-da-memoria.html) — cartas, pares e estado do jogo

### 📁 projetos-cpp — 8 projetos

1. [Calculadora simples](../projetos-cpp/calculadora-simples.cpp) — entrada, operação e saída
2. [Tabuada interativa](../projetos-cpp/tabuada.cpp) — repetição com número escolhido
3. [Jogo de adivinhar o número](../projetos-cpp/jogo-da-adivinhacao.cpp) — tentativa, dica e limite
4. [Verificador de número primo](../projetos-cpp/verificador-de-numero-primo.cpp) — divisão e condição
5. [Sequência de Fibonacci](../projetos-cpp/fibonacci.cpp) — padrão que cresce passo a passo
6. [Conversor decimal para binário](../projetos-cpp/conversor-binario.cpp) — como o computador representa números
7. [Ordenador de números](../projetos-cpp/ordenador-de-numeros.cpp) — vários valores em ordem
8. [Cadastro de alunos](../projetos-cpp/cadastro-de-alunos.cpp) — juntar dados de várias pessoas

**Projetos-ponte** (a mesma ideia em linguagens diferentes):
calculadora (Python/JS/C++), senha (Python/JS) e tarefas (Python/JS).
