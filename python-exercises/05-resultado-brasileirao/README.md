# Sistema de Estatísticas do Brasileirão 2025 em Python

Uma aplicação desenvolvida em Python para registrar, processar e analisar estatísticas dos 20 clubes do Campeonato Brasileiro Série A de 2025. O sistema realiza validações dos dados inseridos, calcula indicadores de desempenho, ordena a classificação final e apresenta um resumo estatístico da competição.

## Objetivo

Simular um sistema de gerenciamento de dados do Campeonato Brasileiro, permitindo registrar informações de cada equipe, calcular estatísticas automaticamente e gerar uma classificação baseada nos critérios oficiais de desempate.

## Tecnologias Utilizadas

- Python 3
- Módulo `os`

## Estrutura do Projeto

```text
.
├── brasileirao_2025.py
└── README.md
```

## Funcionalidades

- Cadastro das estatísticas dos 20 clubes do Brasileirão.
- Validação da quantidade total de partidas disputadas.
- Validação de entradas numéricas.
- Registro de:
  - Vitórias
  - Empates
  - Derrotas
  - Gols Pró
  - Gols Contra
  - Cartões Amarelos
  - Cartões Vermelhos
- Cálculo automático de:
  - Pontuação
  - Saldo de gols
  - Aproveitamento percentual
- Ordenação da tabela de classificação considerando:
  1. Pontos
  2. Número de vitórias
  3. Saldo de gols
- Exibição da classificação final do campeonato.
- Geração de estatísticas gerais da competição.
- Identificação do campeão e dos clubes rebaixados.

## Conceitos Praticados

- Dicionários (`dict`)
- Listas (`list`)
- Dicionários aninhados
- Estruturas condicionais (`if`, `else`)
- Laços de repetição (`for` e `while`)
- Tratamento de exceções (`try` / `except`)
- Conversão de tipos (`int`)
- Expressões lambda (`lambda`)
- Ordenação de coleções utilizando `sorted()`
- Funções nativas (`max()`, `sorted()`)
- Cálculos matemáticos
- Formatação de strings (*f-strings*)
- Validação de entrada de dados
- Organização e manipulação de estruturas de dados complexas

## Habilidades Aprendidas

Durante o desenvolvimento deste projeto foi possível praticar:

- Modelagem de dados utilizando dicionários aninhados.
- Implementação de sistemas completos de cadastro e processamento de informações.
- Aplicação de regras de negócio baseadas em competições esportivas.
- Desenvolvimento de algoritmos para classificação e ordenação de dados.
- Utilização de critérios múltiplos para ordenação de registros.
- Validação de dados para garantir consistência das informações cadastradas.
- Cálculo automático de indicadores estatísticos.
- Geração de relatórios organizados em formato tabular.
- Manipulação eficiente de listas e dicionários.
- Construção de aplicações de terminal voltadas para análise de dados.

## Exemplo de Saída

```text
=========================================================================================================
                              TABELA FINAL - BRASILEIRÃO 2025
=========================================================================================================

Pos  | Time                 | Pts | V | E | D | GP | GC | SG | Aprov (%)
-----------------------------------------------------------------------------------------
1    | Flamengo             | 82  |26 |4 |8 |70 |30 |40 |71.9
2    | Palmeiras            | 79  |24 |7 |7 |65 |31 |34 |69.3
3    | Botafogo             | 75  |22 |9 |7 |63 |35 |28 |65.8
...
20   | Sport                | 27  |6  |9 |23|29 |60 |-31|23.7

=========================================================================================================

================================ RESUMO DO CAMPEONATO ===================================

🏆 CAMPEÃO: Flamengo (82 pts)
🚨 REBAIXADOS (Z-2): Mirassol e Sport
📊 MELHOR APROVEITAMENTO: Flamengo (71.9%)
⚽ MAIOR SALDO DE GOLS: Flamengo (40)
🟨 MAIS CARTÕES AMARELOS: Corinthians (98 cartões)
🟥 MAIS CARTÕES VERMELHOS: Atlético-MG (9 cartões)

=========================================================================================
```
