"""
   len() = funciona como contador de caractere
.strip() = remove os espaços em branço desnecessários
.upper() = cria uma string convertendo os caracteres alfabéticos para maiúscula
.lower() = cria uma string convertendo os caracteres alfabéticos para minúscula 
.isdigit() = retorna verdadeiro se toda a string for numérica. Caso não, retorna FALSE (isso també, vale pra pontos, sinais e vírgulas)
.replace(antigo, novo) = substitui algo antigo por um novo
    ex.: texto = "10.5"
        print(texto.replace(".", ""))
        # Saída: "105" 
"""

import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear') #função pra limpar tela

# 1. Limpa o terminal e exibe o cabeçalho fixo
limpar_tela()
print("=== CONVERSOR INTELIGENTE ===\n")

# 2. Entrada de dados
entrada = input("Digite qualquer valor (texto, número ou booleano): ")

# 3. Lógica para identificar o tipo de dado original
# 'entrada' vem sempre como string do input(), então testamos suas propriedades

# Verifica se é Booleano (ex: True, False, true, false)
if entrada.strip().lower() == "true" or entrada.strip().lower() == "false":
    tipo = "booleano"
    
# Verifica se é Inteiro (permite sinal negativo no início)
elif entrada.isdigit() or (entrada.startswith("-") and entrada[1:].isdigit()):
    tipo = "inteiro"

# Verifica se é Float (ex: 3.14, -10.5)
# Para ser float: precisa ter 1 ponto, o restante deve ser numérico
elif entrada.count(".") == 1 and entrada.replace(".", "").replace("-", "").isdigit():
    tipo = "float"

# Se não se enquadrou nos anteriores, é Texto
else:
    tipo = "texto"

# 4. Cálculo de propriedades
qtd_caracteres = len(entrada)
em_maiusculo = entrada.upper()
em_minusculo = entrada.lower()

# 5. Saída formatada de dados
print("\n--- Análise do Valor ---")
print(f"• Tipo encontrado:            {tipo}")
print(f"• Quantidade de caracteres:   {qtd_caracteres}")
print(f"• Representação em maiúsculas: {em_maiusculo}")
print(f"• Representação em minúsculas: {em_minusculo}")