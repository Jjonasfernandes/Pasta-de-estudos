# Agenda Telefônica em Python

Uma aplicação de terminal desenvolvida em Python para gerenciar uma agenda telefônica. O sistema permite adicionar, buscar, atualizar, remover e listar contatos utilizando **dicionários** como estrutura principal de armazenamento.

##  Objetivo

Desenvolver uma agenda telefônica interativa que permita ao usuário realizar operações básicas de gerenciamento de contatos, aplicando conceitos fundamentais da linguagem Python e de estruturas de dados.

##  Tecnologias Utilizadas

- Python 3
- Módulo `os`

##  Estrutura do Projeto

```text
.
├── agenda_telefonica.py
└── README.md
```

## 📋 Funcionalidades

- Adicionar novos contatos.
- Buscar contatos pelo nome.
- Atualizar telefone e/ou e-mail de um contato.
- Remover contatos da agenda.
- Listar todos os contatos cadastrados.
- Validação para impedir nomes vazios.
- Verificação de contatos duplicados.
- Busca sem diferenciação entre letras maiúsculas e minúsculas.
- Menu interativo para navegação entre as funcionalidades.

##  Conceitos Praticados

- Dicionários (`dict`)
- Dicionários aninhados
- Estruturas condicionais (`if`, `elif`, `else`)
- Laços de repetição (`while` e `for`)
- Funções
- Manipulação de strings
- Validação de entrada de dados
- Métodos de dicionários (`keys()`, `items()`)
- Remoção de elementos (`del`)
- Enumeração com `enumerate()`
- Limpeza da tela utilizando o módulo `os`

##  Habilidades Aprendidas

Durante o desenvolvimento deste projeto foi possível praticar:

- Organização de dados utilizando dicionários aninhados.
- Desenvolvimento de sistemas CRUD (*Create, Read, Update and Delete*).
- Implementação de menus interativos em aplicações de terminal.
- Validação de entradas para aumentar a confiabilidade do sistema.
- Busca de informações sem distinção entre letras maiúsculas e minúsculas.
- Atualização parcial de registros sem sobrescrever informações existentes.
- Manipulação dinâmica de coleções de dados.
- Aplicação de boas práticas na organização e divisão lógica do código.
- Construção de aplicações com fluxo contínuo utilizando laços de repetição.
- Desenvolvimento de lógica voltada para gerenciamento de dados em memória.

## 💻 Exemplo de Execução

```text
=== AGENDA TELEFÔNICA ===

1 - Adicionar contato
2 - Buscar contato
3 - Atualizar contato
4 - Remover contato
5 - Listar todos os contatos
6 - Encerrar

Escolha uma opção: 1

--- Adicionar Novo Contato ---
Digite o nome: João
Digite o telefone: (21) 99999-9999
Digite o e-mail: joao@email.com

✅ Contato 'João' adicionado com sucesso!
```

Listagem dos contatos:

```text
=== LISTA DE CONTATOS ===

1. Nome: João
   Telefone: (21) 99999-9999
   E-mail:   joao@email.com
------------------------------

2. Nome: Maria
   Telefone: (11) 98888-8888
   E-mail:   maria@email.com
------------------------------
```

## 📄 Licença

Este projeto foi desenvolvido para fins de estudo e prática da linguagem Python. KEEO LEARNING!