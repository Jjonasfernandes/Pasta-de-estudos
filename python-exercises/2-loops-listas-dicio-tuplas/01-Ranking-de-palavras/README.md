## Dificuldade ⭐⭐⭐⭐☆ (Difícil)

# 📊 Ranking de Frequência de Palavras

Um programa desenvolvido em Python para analisar um texto, contabilizar a frequência de cada palavra e gerar um ranking em ordem decrescente de ocorrências, utilizando apenas estruturas nativas da linguagem.

---

## Sobre o Projeto

Este projeto recebe um texto informado pelo usuário, realiza sua normalização (remoção de pontuações e conversão para letras minúsculas), contabiliza a frequência de cada palavra utilizando um **dicionário** e, por fim, organiza os resultados em um ranking.

Como desafio adicional, a ordenação é feita manualmente através do algoritmo **Bubble Sort**, sem utilizar funções prontas como `sorted()` ou bibliotecas externas.

O objetivo é praticar manipulação de strings, listas, tuplas, dicionários e algoritmos de ordenação.

---

## Lógica da Solução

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
Converter para letras minúsculas
   │
   ▼
Remover pontuações
   │
   ▼
Separar o texto em palavras
   │
   ▼
Contar a frequência de cada palavra
(utilizando um dicionário)
   │
   ▼
Converter o dicionário em uma lista de tuplas
   │
   ▼
Ordenar utilizando Bubble Sort
   │
   ▼
Exibir o ranking de frequência
```

---

##  Conceitos Aplicados

* Entrada e saída de dados (`input()` e `print()`)
* Manipulação de strings
* Métodos `.lower()` e `.split()`
* Estruturas condicionais (`if` e `else`)
* Laços de repetição (`for`)
* Dicionários
* Listas
* Tuplas
* Operador `in` e `not in`
* Algoritmo Bubble Sort
* Contagem de frequência
* Percurso de coleções utilizando `.items()`

---

##  O que este exercício ensina

Ao concluir este exercício, você será capaz de:

* Normalizar textos antes do processamento.
* Contabilizar ocorrências utilizando dicionários.
* Converter estruturas de dados para facilitar algoritmos posteriores.
* Implementar um algoritmo de ordenação manual.
* Trabalhar em conjunto com **strings**, **listas**, **tuplas** e **dicionários**.
* Desenvolver algoritmos de análise textual utilizando apenas recursos nativos do Python.

Esses conceitos são amplamente utilizados em áreas como **Ciência de Dados**, **Processamento de Linguagem Natural (NLP)**, **Motores de Busca**, **Análise de Sentimentos**, **Web Scraping** e **Mineração de Texto**.

---

##  Exemplo de execução

### Entrada

```text
Quando a luz dos olhos meus e a luz dos olhos seus resolvem se encontrar
```

### Saída

```text
--- Ranking de Palavras ---

a -> 2
luz -> 2
dos -> 2
olhos -> 2
quando -> 1
meus -> 1
e -> 1
seus -> 1
resolvem -> 1
se -> 1
encontrar -> 1
```

---

## Licença

Este projeto é totalmente livre para fins acadêmicos, estudos de algoritmos e estrutura de dados em Python. 
"KEEP LEARNING!"