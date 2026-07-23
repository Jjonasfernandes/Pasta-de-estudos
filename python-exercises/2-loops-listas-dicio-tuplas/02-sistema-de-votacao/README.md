# Sistema de Votação em Python

Um sistema simples de votação desenvolvido em Python, utilizando **dicionários**, **laços de repetição** e **estruturas condicionais** para registrar votos, validar entradas e exibir o resultado final da eleição.

##  Objetivo:

Simular um processo de votação eletrônica, permitindo que usuários votem em candidatos pré-cadastrados, contabilizando os votos e apresentando o vencedor (ou identificando um empate), além da porcentagem de votos de cada candidato.

##  Tecnologias Utilizadas:

- Python 3
- Módulo `os`

##  Estrutura do Projeto:

```text
.
├── sistema_votacao.py
└── README.md
```

##  Funcionalidades

- Cadastro de candidatos utilizando dicionários.
- Registro de votos.
- Validação da entrada do usuário.
- Tratamento de candidatos inexistentes.
- Encerramento da votação por comando do usuário.
- Contagem automática dos votos.
- Identificação do vencedor.
- Verificação de empate.
- Cálculo do percentual de votos de cada candidato.

##  Conceitos Praticados

- Dicionários (`dict`)
- Estruturas condicionais (`if`, `else`)
- Laços de repetição (`while` e `for`)
- Funções
- Manipulação de strings
- Conversão de tipos (`int`)
- Validação de entrada de dados
- Operações matemáticas
- Funções nativas (`sum()`, `max()`, `count()`)
- Limpeza da tela utilizando o módulo `os`

##  Habilidades Aprendidas

Durante o desenvolvimento deste projeto foi possível praticar:

- Organização de informações utilizando dicionários.
- Implementação de menus interativos no terminal.
- Validação de entradas para evitar erros de execução.
- Desenvolvimento de sistemas orientados por repetição contínua (`while True`).
- Contagem e armazenamento de dados em estruturas de dados.
- Cálculo de porcentagens a partir de dados coletados.
- Utilização de funções nativas do Python para simplificar algoritmos.
- Implementação de regras de negócio, como identificação de vencedores e tratamento de empates.
- Separação do código em etapas lógicas, tornando-o mais organizado e legível.
- Desenvolvimento de lógica de programação aplicada a problemas do mundo real.

##  Exemplo de Execução

```text
=== SISTEMA DE VOTAÇÃO ===

--- Opções de Voto ---
1 - João
2 - Maria
3 - Pedro
0 - Encerrar votação

Digite o número do seu voto: 2

✅ Voto computado para Maria!
```

Após o encerramento:

```text
=== RESULTADO DA VOTAÇÃO ===

🏆 Vencedor: Maria

🗳️ Total de votos computados: 10

--- Percentual por Candidato ---
• João: 3 voto(s) (30.00%)
• Maria: 5 voto(s) (50.00%)
• Pedro: 2 voto(s) (20.00%)
```

##  Licença

Este projeto foi desenvolvido para fins de estudo e prática da linguagem Python. "Keep learning!"