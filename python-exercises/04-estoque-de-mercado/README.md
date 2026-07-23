# Gerenciador de Estoque em Python

Um sistema de gerenciamento de estoque desenvolvido em Python para simular o controle de produtos de um supermercado. A aplicação permite cadastrar, excluir e listar produtos, além de gerar relatórios estatísticos sobre o estoque utilizando **dicionários**, **estruturas condicionais** e **laços de repetição**.

## 🎯 Objetivo

Desenvolver uma aplicação de terminal capaz de realizar o gerenciamento de um estoque de produtos, aplicando conceitos fundamentais da linguagem Python, validação de dados e manipulação de estruturas de dados.

## 🚀 Tecnologias Utilizadas

- Python 3
- Módulo `os`

## 📂 Estrutura do Projeto

```text
.
├── gerenciador_estoque.py
└── README.md
```

## Funcionalidades

- Cadastro de novos produtos.
- Exclusão de produtos cadastrados.
- Listagem completa do estoque.
- Exibição do subtotal de cada produto.
- Cálculo do valor total do estoque.
- Identificação do produto mais caro.
- Identificação do produto mais barato.
- Cálculo da média dos preços dos produtos.
- Validação de preços e quantidades.
- Verificação de produtos duplicados.
- Busca de produtos sem diferenciar letras maiúsculas e minúsculas.
- Menu interativo para navegação entre as funcionalidades.

## Conceitos Praticados

- Dicionários (`dict`)
- Dicionários aninhados
- Estruturas condicionais (`if`, `elif`, `else`)
- Laços de repetição (`while` e `for`)
- Funções
- Expressões lambda (`lambda`)
- Compreensão de geradores (*Generator Expressions*)
- Tratamento de exceções (`try` / `except`)
- Conversão de tipos (`int` e `float`)
- Manipulação de strings
- Métodos de dicionários (`keys()`, `items()`, `values()`)
- Funções nativas (`max()`, `min()`, `sum()`, `len()`)
- Validação de entrada de dados
- Limpeza da tela utilizando o módulo `os`

## Habilidades Aprendidas

Durante o desenvolvimento deste projeto foi possível praticar:

- Modelagem de dados utilizando dicionários aninhados.
- Desenvolvimento de aplicações CRUD para gerenciamento de informações.
- Implementação de validações para entrada de dados numéricos.
- Utilização de tratamento de exceções para tornar o programa mais robusto.
- Manipulação e consulta eficiente de coleções utilizando dicionários.
- Aplicação de funções nativas para geração de estatísticas.
- Cálculo de subtotais, médias e valores acumulados.
- Desenvolvimento de algoritmos para identificação de valores máximos e mínimos.
- Organização de sistemas em módulos lógicos e de fácil manutenção.
- Construção de aplicações interativas executadas diretamente no terminal.

## Exemplo de Execução

```text
=== GERENCIADOR DE ESTOQUE - SUPERMERCADO ===

1 - Cadastrar produto
2 - Excluir produto
3 - Listar estoque
4 - Relatório e Estatísticas
5 - Sair

Escolha uma opção: 1

--- Cadastrar Novo Produto ---

Nome do produto: Arroz
Preço unitário (R$): 29.90
Quantidade em estoque: 15

 Produto 'Arroz' cadastrado com sucesso!
```

Exemplo do relatório:

```text
=== RELATÓRIO DE ESTOQUE ===

 * Produto mais caro:   Café (R$ 24.90)
 * Produto mais barato: Sal (R$ 3.99)
 * Média dos preços:    R$ 12.76
 * Valor total em estoque: R$ 684.50
```
