# 🔐 Validador de Senhas

## 📖 Descrição

Este projeto consiste em um **validador de senhas** de um cofre digital, desenvolvido em Python com o objetivo de praticar estruturas condicionais, laços de repetição e manipulação de strings.

O programa analisa a senha informada pelo usuário e verifica se ela atende aos principais critérios de segurança utilizados em sistemas de autenticação.

Ao final da execução, é exibido um relatório indicando quais requisitos foram atendidos e se a senha é considerada válida.

---

## 🎯 Objetivos de aprendizagem

Este exercício foi desenvolvido para reforçar os seguintes conceitos:

* Entrada e saída de dados
* Variáveis de controle (Flags)
* Estruturas condicionais (`if`, `elif` e `else`)
* Laços de repetição (`for`)
* Manipulação de strings
* Métodos da classe `str`
* Operadores lógicos
* Validação de dados
* Organização do código em funções

---

## 📚 Conceitos praticados

| Conceito            | Aplicação                                                            |
| ------------------- | -------------------------------------------------------------------- |
| Funções             | Organização do código através da função `limpar_tela()`              |
| Variáveis Booleanas | Controle dos critérios de validação da senha                         |
| Laço `for`          | Percorre cada caractere da senha                                     |
| Condicionais        | Verifica cada requisito individualmente                              |
| Operadores Lógicos  | Combina todas as verificações para determinar se a senha é válida    |
| Métodos de Strings  | `isupper()`, `islower()` e `isdigit()`                               |
| Operador `in`       | Verifica se o caractere pertence ao conjunto de caracteres especiais |

---

## 🔒 Critérios de validação

Uma senha será considerada válida somente quando atender **todos** os requisitos abaixo:

* Possuir pelo menos **12 caracteres**;
* Conter **ao menos uma letra maiúscula**;
* Conter **ao menos uma letra minúscula**;
* Conter **ao menos um número**;
* Conter **ao menos um caractere especial**.

Caso qualquer um dos critérios não seja atendido, a senha será considerada inválida.

---

## ▶️ Como executar

1. Certifique-se de possuir o Python instalado.
2. Execute o arquivo pelo terminal:

```bash
python validador_senhas.py
```

---

## 💻 Exemplo de execução

### Senha válida

```text
=== VALIDADOR DE SENHAS ===

Digite a senha para validação:
Python@2025!

----- Relatório de Requisitos -----

• Mínimo de 12 caracteres:  ✓ OK
• Pelo menos 1 maiúscula:   ✓ OK
• Pelo menos 1 minúscula:   ✓ OK
• Pelo menos 1 número:      ✓ OK
• Pelo menos 1 especial:    ✓ OK

--- Resultado Final ---

Senha digitada: Python@2025!

🟢 SENHA VÁLIDA! Todos os critérios foram atendidos.
```

---

### Senha inválida

```text
Digite a senha para validação:
python123

----- Relatório de Requisitos -----

• Mínimo de 12 caracteres:  ❌ Falhou
• Pelo menos 1 maiúscula:   ❌ Falhou
• Pelo menos 1 minúscula:   ✓ OK
• Pelo menos 1 número:      ✓ OK
• Pelo menos 1 especial:    ❌ Falhou

--- Resultado Final ---

🔴 SENHA INVÁLIDA! Corrija os pontos indicados acima.
```

---

## 📂 Estrutura do algoritmo

```text
Início
   │
   ├── Limpar o terminal
   ├── Receber a senha
   │
   ├── Inicializar as variáveis de controle
   │
   ├── Verificar tamanho mínimo
   │
   ├── Percorrer cada caractere da senha
   │      │
   │      ├── É letra maiúscula?
   │      ├── É letra minúscula?
   │      ├── É número?
   │      └── É caractere especial?
   │
   ├── Avaliar todos os critérios
   │
   ├── Exibir relatório
   │
   └── Informar se a senha é válida
```

---

## 🧠 Complexidade

* **Tempo:** O(n), onde **n** representa a quantidade de caracteres da senha.
* **Espaço:** O(1), pois o programa utiliza apenas variáveis auxiliares, independentemente do tamanho da entrada.

---

## 🚀 Possíveis melhorias

Este projeto pode ser expandido para incluir funcionalidades como:

* Utilização de expressões regulares (`re`).
* Tratamento de exceções (`try`/`except`).
* Geração automática de senhas seguras.
* Verificação de senhas comprometidas utilizando APIs (como *Have I Been Pwned*).
* Armazenamento de senhas utilizando algoritmos de hash (`bcrypt`, `argon2`).
* Interface gráfica utilizando Tkinter ou PyQt.
* Interface web utilizando Flask ou FastAPI.
* Testes automatizados com `pytest`.

---

## 💡 O que aprendi

Este exercício demonstra como combinar diferentes estruturas da linguagem Python para resolver um problema comum no desenvolvimento de software: a validação de dados fornecidos pelo usuário.

Além de reforçar conceitos fundamentais como laços de repetição, condicionais e manipulação de strings, o projeto também evidencia a importância da validação de entradas para a construção de aplicações mais seguras e confiáveis.

Esses conceitos servem como base para sistemas de autenticação, cadastros de usuários, aplicações web, APIs e diversos outros projetos que exigem controle de acesso e segurança da informação.
