# Tecnologia da Informação e Programação

Conteúdo prático sobre tecnologia da informação, programação de computadores e segurança digital — direto ao ponto, para quem quer aprender e se proteger.

Por **Marcos Melo** · Programador, com pós-graduação em Computação Forense  
Instagram: [@teachercomputing](https://www.instagram.com/teachercomputing)

---

## 1. Nunca salve senha direto no código

Senha, token ou chave de API escritos no código vão parar no histórico do Git — e apagar depois não apaga do histórico.

❌ Errado:

```python
senha_banco = "minha-senha"
token_api = "meu-token"
```

✅ Certo: leia de variáveis de ambiente.

```python
import os

senha_banco = os.environ["SENHA_BANCO"]
token_api = os.environ["TOKEN_API"]
```

E mantenha o arquivo `.env` fora do repositório, listado no `.gitignore`. No repositório, deixe só um `.env.example` sem valores reais.

## 2. Três sinais de que um PC pode ter sido invadido

1. **Mouse se mexendo sozinho** ou programas abrindo sem você ter aberto.
2. **Antivírus desativado sozinho** ou lentidão fora do normal, do nada.
3. **E-mails ou senhas alterados** que você não trocou.

Esses sinais não provam uma invasão, mas são motivo suficiente para verificar a segurança do computador e ativar a verificação em duas etapas nas contas importantes.

## 3. Verificação em duas etapas: ative hoje

Senha vazada é a porta de entrada mais comum. Com a verificação em duas etapas ativada, mesmo quem descobre sua senha ainda precisa do segundo fator para entrar.

Priorize: e-mail principal, contas bancárias, redes sociais e o próprio GitHub.

## 4. Computação forense em uma frase

É a área que coleta, preserva e analisa evidências digitais — arquivos, registros e rastros em sistemas — de forma que possam ser usadas para esclarecer o que aconteceu, inclusive em investigações.

Um cuidado básico de quem trabalha com evidência: **não altere o original**. Trabalhe sempre sobre uma cópia e registre cada passo.

---

## Pequenos projetos para aulas 💻

Projetos curtos e comentados em Python, JavaScript e C++, pensados
para alunos do ensino médio. Veja o índice completo em
[projetos](projetos/README.md).

**Python 🐍**

- [Calculadora de médias](projetos-python/calculadora-de-medias.py) — média dos 4 bimestres e situação do aluno
- [Gerador de senhas seguras](projetos-python/gerador-de-senhas.py) — senhas fortes com o módulo `secrets`
- [Conversor de temperaturas](projetos-python/conversor-de-temperaturas.py) — Celsius, Fahrenheit e Kelvin
- [Quiz de informática](projetos-python/quiz-de-informatica.py) — perguntas e respostas com pontuação
- [Contador de vogais e palavras](projetos-python/contador-de-vogais-e-palavras.py) — análise de texto
- [Conversor de moedas](projetos-python/conversor-de-moedas.py) — real, dólar e euro com a cotação do dia (sugestão de um estudante!)
- [Organizador de tarefas](projetos-python/organizador-de-tarefas.py) — tarefas salvas em arquivo de texto (sugestão de um estudante!)
- [Jogo da forca](projetos-python/jogo-da-forca.py) — adivinhar a palavra letra por letra
- [Caixa eletrônico](projetos-python/caixa-eletronico.py) — saldo, depósito e saque
- [Sorteador de alunos](projetos-python/sorteador-de-alunos.py) — sorteio sem repetir
- [Agenda de contatos](projetos-python/agenda-de-contatos.py) — cadastrar, buscar e apagar, salvando em arquivo
- [Controle de gastos](projetos-python/controle-de-gastos.py) — entradas, saídas e resumo por categoria
- [Jogo da velha](projetos-python/jogo-da-velha.py) — contra o computador, que bloqueia e tenta vencer
- [Biblioteca de livros](projetos-python/biblioteca-de-livros.py) — emprestar, devolver e buscar
- [Analisador de notas](projetos-python/analisador-de-notas.py) — média, maior, menor e situação da turma
- [Validador de CPF](projetos-python/validador-de-cpf.py) — confere os dígitos verificadores
- [Pomodoro](projetos-python/pomodoro.py) — foco e pausa com contagem regressiva
- [Cadastro de produtos](projetos-python/cadastro-de-produtos.py) — estoque, vendas e alerta de estoque baixo
- [Tradutor Morse](projetos-python/tradutor-morse.py) — texto para Morse e Morse para texto
- [Simulador de eleição](projetos-python/simulador-de-eleicao.py) — votação, apuração e gráfico em texto

**JavaScript 🌐** (abre no navegador, sem instalar nada)

- [Calculadora de IMC](projetos-javascript/calculadora-de-imc.html) — peso, altura e classificação
- [Relógio digital](projetos-javascript/relogio-digital.html) — hora atual a cada segundo
- [Pedra, papel e tesoura](projetos-javascript/pedra-papel-tesoura.html) — jogo com placar
- [Calculadora simples](projetos-javascript/calculadora-simples.html) — botões e visor
- [Gerador de senhas](projetos-javascript/gerador-de-senhas.html) — senha aleatória com botão de copiar
- [Lista de tarefas](projetos-javascript/lista-de-tarefas.html) — adicionar, concluir e apagar
- [Cronômetro](projetos-javascript/cronometro.html) — iniciar, pausar e zerar
- [Jogo da memória](projetos-javascript/jogo-da-memoria.html) — ache os pares
- [Força da senha](projetos-javascript/forca-da-senha.html) — fraca, média ou forte
- [Jogo da velha](projetos-javascript/jogo-da-velha.html) — contra o computador ou 2 jogadores, com placar
- [Quiz interativo](projetos-javascript/quiz-interativo.html) — perguntas com tempo e placar
- [Conversor de moedas](projetos-javascript/conversor-de-moedas.html) — real, dólar e euro com cotação digitada
- [Lista de compras](projetos-javascript/lista-de-compras.html) — preço, quantidade e total
- [Pomodoro visual](projetos-javascript/pomodoro.html) — foco/pausa com barra de progresso
- [Sorteador de nomes](projetos-javascript/sorteador-de-nomes.html) — sorteio sem repetir, com histórico
- [Calculadora de juros](projetos-javascript/calculadora-de-juros.html) — simples e compostos, mês a mês
- [Jogo do clique rápido](projetos-javascript/jogo-do-clique.html) — cliques em 10 segundos e recorde
- [Agenda de contatos](projetos-javascript/agenda-de-contatos.html) — adicionar, buscar e apagar na página
- [Piano virtual](projetos-javascript/piano-virtual.html) — teclas que tocam sons no navegador
- [Galeria de fotos](projetos-javascript/galeria-de-fotos.html) — anterior/próxima e miniaturas

**C++ ⚙️**

- [Tabuada interativa](projetos-cpp/tabuada.cpp) — tabuada com mini-desafio
- [Jogo da adivinhação](projetos-cpp/jogo-da-adivinhacao.cpp) — adivinhe o número de 1 a 100
- [Cadastro de alunos](projetos-cpp/cadastro-de-alunos.cpp) — média da turma e maior nota
- [Calculadora simples](projetos-cpp/calculadora-simples.cpp) — quatro operações com menu
- [Verificador de número primo](projetos-cpp/verificador-de-numero-primo.cpp) — primos até 100
- [Conversor binário](projetos-cpp/conversor-binario.cpp) — decimal para binário
- [Fibonacci](projetos-cpp/fibonacci.cpp) — sequência clássica
- [Ordenador de números](projetos-cpp/ordenador-de-numeros.cpp) — método da bolha
- [Agenda de contatos](projetos-cpp/agenda-de-contatos.cpp) — cadastrar, buscar e apagar
- [Controle de estoque](projetos-cpp/controle-de-estoque.cpp) — produto, preço, quantidade e alerta
- [Jogo da velha](projetos-cpp/jogo-da-velha.cpp) — tabuleiro 3x3 para dois jogadores
- [Biblioteca](projetos-cpp/biblioteca.cpp) — cadastrar, emprestar e devolver
- [Estatísticas de notas](projetos-cpp/estatisticas-de-notas.cpp) — média, mediana, maior e menor
- [Validador de CPF](projetos-cpp/validador-de-cpf.cpp) — dígitos verificadores
- [Caixa de loja](projetos-cpp/caixa-de-loja.cpp) — carrinho, desconto e troco
- [Conversor de unidades](projetos-cpp/conversor-de-unidades.cpp) — comprimento, peso e temperatura
- [Simulador de eleição](projetos-cpp/simulador-de-eleicao.cpp) — votos, percentuais e vencedor
- [Tradutor Morse](projetos-cpp/tradutor-morse.cpp) — texto para Morse e volta
- [Batalha naval](projetos-cpp/batalha-naval.cpp) — tabuleiro 5x5 e tiros
- [Gerenciador de tarefas](projetos-cpp/gerenciador-de-tarefas.cpp) — prioridade e conclusão

Cada arquivo traz os conceitos trabalhados e desafios para os alunos
continuarem.

## Em breve

- Mais projetos de Python e C++ para sala de aula
- Boas práticas de segurança para desenvolvedores
- Curiosidades de computação forense

Sugestões de tema são bem-vindas nas *issues* deste repositório.
