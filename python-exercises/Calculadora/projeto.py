# função que achei na internet pra limpar o terminar e mover o cursor para o topo
LIMPAR = "\033[H\033[J" 

# 1. Entrada de dados
print(LIMPAR + "=== CALCULADORA SIMPLES ===\n")
entrada_num1 = input("Digite o primeiro número: ")
operador = input("Digite o operador (+, -, *, /): ")
entrada_num2 = input("Digite o segundo número: ")

# 2. Tipos de dados e Variáveis (conversão para float)
num1 = float(entrada_num1)
num2 = float(entrada_num2)

# Exibição dos elementos identificados
print("\n--- Elementos Identificados ---")
print("Primeiro Operando:", num1)
print("Operador:          ", operador)
print("Segundo Operando:  ", num2)

# 3. Operadores de comparação, lógicos e aritméticos para realizar o cálculo
if operador == "+":
    resultado = num1 + num2
    resultado = round(resultado, 3) # mantém sempre o resultado em até 3 casas decimais
    print("\n--- Resultado ---")
    print(num1, "+", num2, "=", resultado)

elif operador == "-":
    resultado = num1 - num2
    resultado = round(resultado, 3)
    print("\n--- Resultado ---")
    print(num1, "-", num2, "=", resultado)

elif operador == "*":
    resultado = num1 * num2
    resultado = round(resultado, 3)
    print("\n--- Resultado ---")
    print(num1, "*", num2, "=", resultado)

elif operador == "/":
    if num2 == 0:
        print("\nErro: Não é possível dividir por zero!")
    else:
        resultado = num1 / num2
        resultado = round(resultado, 3)
        print("\n--- Resultado ---")
        print(num1, "/", num2, "=", resultado)

else:
    print("\nOperador inválido! Use apenas +, -, * ou /.")