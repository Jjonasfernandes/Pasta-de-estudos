## Dificuldade ⭐⭐⭐☆☆ (Médio)

# 📝 Analisador de Texto

Um programa desenvolvido em Python para analisar uma palavra, frase ou texto informado pelo usuário, identificando estatísticas como quantidade de palavras, letras, vogais, consoantes, números, caracteres especiais e o tamanho das palavras.

---

## 📌 Sobre o Projeto

Este projeto realiza uma análise completa de um texto digitado pelo usuário utilizando apenas recursos nativos do Python.

Durante a execução, o programa percorre o texto caractere por caractere para identificar diferentes tipos de informação e, posteriormente, analisa cada palavra individualmente para descobrir qual é a maior e a menor palavra da entrada.

O objetivo principal é praticar manipulação de strings, estruturas condicionais, laços de repetição e algoritmos de análise de texto.

---

## 🛠️ Lógica da Solução

```text
Início
   │
   ▼
Limpar o terminal
   │
   ▼
Receber o texto
   │
   ▼
O texto está vazio?
   │
   ├── Sim → Exibir mensagem e finalizar
   │
   └── Não
         │
         ▼
Inicializar contadores
         │
         ▼
Percorrer cada caractere
         │
         ├── É letra?
         │      ├── Vogal
         │      └── Consoante
         │
         ├── É número?
         │
         └── É caractere especial?
         │
         ▼
Separar palavras
         │
         ▼
Remover pontuações
         │
         ▼
Encontrar maior palavra
Encontrar menor palavra
         │
         ▼
Exibir relatório completo
```

---

## 💻 Conceitos Aplicados

* Entrada e saída de dados (`input()` e `print()`)
* Manipulação de strings
* Método `.strip()`
* Método `.split()`
* Métodos `isalpha()`, `isdigit()` e `isalnum()`
* Conversão para letras minúsculas (`lower()`)
* Estruturas condicionais (`if`, `else`)
* Laço de repetição (`for`)
* Variáveis acumuladoras
* Comparação de tamanhos utilizando `len()`
* Listas
* Processamento de texto caractere por caractere

---

## 📚 O que este exercício ensina

Ao concluir este exercício, você será capaz de:

* Percorrer textos utilizando laços de repetição.
* Identificar diferentes tipos de caracteres utilizando métodos da classe `str`.
* Manipular e limpar strings antes de processá-las.
* Separar um texto em palavras utilizando listas.
* Criar algoritmos para contagem de elementos.
* Comparar palavras utilizando seu tamanho.
* Desenvolver programas capazes de extrair informações úteis de textos.

Esses conceitos são amplamente utilizados em áreas como análise de dados, processamento de linguagem natural (NLP), mineração de texto, web scraping e desenvolvimento de aplicações que manipulam grandes volumes de informação textual.


