import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear') 

# 1. Limpa o terminal e exibe o cabeçalho
limpar_tela()
print("=== VALIDADOR DE SENHAS ===\n")

# 2. Entrada de dados
senha = input("Digite a senha para validação: ")

# 3. Variáveis de controle (Flags)
tem_tamanho_minimo = False
tem_maiuscula = False
tem_minuscula = False
tem_numero = False
tem_especial = False

# 4. Verificação do tamanho
if len(senha) >= 12:
    tem_tamanho_minimo = True

# String com caracteres especiais comuns para consulta
caracteres_especiais = "!@#$%^&*()_+-=[]{}|;:',.<>/?\\\"~`"

# 5. Análise caractere por caractere
for caractere in senha:
    # Verifica se é letra maiúscula
    if caractere.isupper():
        tem_maiuscula = True
    
    # Verifica se é letra minúscula
    elif caractere.islower():
        tem_minuscula = True
    
    # Verifica se é número
    elif caractere.isdigit():
        tem_numero = True
    
    # Verifica se está na lista de caracteres especiais
    elif caractere in caracteres_especiais:
        tem_especial = True

# 6. Avaliação final
# A senha só é válida se TODAS as condições forem verdadeiras
senha_valida = (
    tem_tamanho_minimo and 
    tem_maiuscula and 
    tem_minuscula and 
    tem_numero and 
    tem_especial
)

# 7. Exibição do relatório de requisitos
print("\n----- Relatório de Requisitos -----")
print("• Mínimo de 12 caracteres: ", "✓ OK" if tem_tamanho_minimo else "❌ Falhou")
print("• Pelo menos 1 maiúscula:  ", "✓ OK" if tem_maiuscula else "❌ Falhou")
print("• Pelo menos 1 minúscula:  ", "✓ OK" if tem_minuscula else "❌ Falhou")
print("• Pelo menos 1 número:     ", "✓ OK" if tem_numero else "❌ Falhou")
print("• Pelo menos 1 especial:   ", "✓ OK" if tem_especial else "❌ Falhou")

print("\n--- Resultado Final ---")
print(f"Senha digitada: {senha}\n")

if senha_valida:
    print("🟢 SENHA VÁLIDA! Todos os critérios foram atendidos.\n")
else:
    print("🔴 SENHA INVÁLIDA! Corrija os pontos indicados acima.\n")