
## Dificuldade ⭐⭐⭐⭐☆

# 🔍 Conversor e Analista Inteligente de Tipos em Python

Um script em Python projetado para identificar dinamicamente o **tipo real de dado (informação)** a partir de uma entrada de texto (`input`), analisando suas propriedades sem depender de conversões diretas que gerem exceções (`try/except`).

---

## 📌 Sobre o Projeto

Por padrão, a função `input()` em Python lê qualquer dado fornecido pelo usuário como uma *string*. Este projeto aplica verificações condicionais e métodos nativos de manipulação de texto para classificar se a entrada é um **booleano**, **número inteiro**, **número decimal (float)** ou **texto comum**.

### Key Features (Funcionalidades)
- **Limpeza do Terminal:** Detecção automática do sistema operacional (`Windows` ou `Linux/macOS`) para manter a interface limpa.
- **Detecção de Booleanos:** Identifica variações como `True`, `true`, `FALSE`, etc.
- **Suporte a Números Negativos:** Trata corretamente sinais de menos (`-`) para inteiros e decimais.
- **Validação de Decimais (Float):** Garante a contagem exata de pontos decimais sem quebrar a execução.
- **Análise de Propriedades:** Exibe tamanho do texto e transformações para maiúsculas/minúsculas.

---

## 🛠️ Lógica de Classificação

O fluxo de decisão avalia a entrada na seguinte ordem de prioridade:

[ Entrada do Usuário ]
        │
        ▼                
1. É 'true' ou 'false'? (Ignora maiúsculas/espaços)    
├── SIM ──> Tipo: BOOLEANO
└── NÃO ──> 2. É formado apenas por dígitos (ou '-' seguido de dígitos)?
    ├── SIM ──> Tipo: INTEIRO
    └── NÃO ──> 3. Possui apenas 1 ponto e o restante é numérico?
        ├── SIM ──> Tipo: FLOAT
        └── NÃO ──> Tipo: TEXTO

💻 Conceitos Aplicados
* Módulo nativo os para integração com o sistema operacional.

* Métodos de manipulação de String: .strip(), .lower(), .upper(), .isdigit(), .startswith(), .count() e .replace().

* Operadores Lógicos (and, or) e Estruturas Condicionais (if / elif / else).

* Interpolação de Strings com f-strings.