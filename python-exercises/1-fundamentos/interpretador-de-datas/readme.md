# 📅 Interpretador e Validador de Datas em Python

Um script em Python focado em lógica de programação pura para recepção, validação rigorosa e formatação por extenso de datas em múltiplos formatos.

---

## 📌 Sobre o Projeto

O objetivo principal deste projeto é processar entradas de data informadas pelo usuário sem a dependência de bibliotecas externas de data (como `datetime`), aplicando verificações condicionais e manipulação de strings.

### Key Features (Funcionalidades)
- **Reconhecimento Multi-separador:** Suporta `/` e `-`.
- **Detecção de Formato:** Identifica automaticamente os formatos `DD/MM/AAAA`, `DD-MM-AAAA` e `AAAA-MM-DD`.
- **Sanitização e Validação:**
  - Checa se o texto possui exatamente 3 componentes numéricos.
  - Valida o intervalo dos meses (1 a 12).
  - Trata o limite exato de dias de cada mês.
  - Considera **anos bissextos** para validação do mês de fevereiro (29 dias).
- **Escrita por Extenso:** Converte o número do mês para o nome correspondente em português.

---

## 🛠️ Lógica de Validação

A validação do programa ocorre em três etapas encadeadas:

[ Entrada do Usuário ]
│
▼

Fatiamento (split por '/' ou '-')
│
▼

Validação Estrutural (len == 3 e apenas dígitos)
│
▼

Validação Regra de Negócio (Anos bissextos, meses e limites de dias)
│
▼
[ Saída Formatada por Extenso ]

---

## 🚀 Como Executar

1. Certifique-se de ter o **Python 3.x** instalado.
2. Clone ou baixe este repositório.
3. Execute o arquivo principal via terminal:

```bash
python interpretador_datas.


💻 Conceitos Aplicados
Manipulação de Strings (.split(), .strip(), .isdigit())

Estruturas de Controle de Fluxo (if / elif / else)

Manipulação de Listas e Fatiamento de Índices

Operadores Lógicos (and, or, not) e Aritméticos (Módulo %)