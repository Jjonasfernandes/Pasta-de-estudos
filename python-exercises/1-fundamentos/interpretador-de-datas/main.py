import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

# 1. Limpa a tela e exibe o cabeçalho
limpar_tela()
print("=== INTERPRETADOR DE DATAS ===\n")

# 2. Entrada de dados
data_input = input("Digite uma data (ex: 12/03/2025, 12-03-2025 ou 2025-03-12): ").strip()

# Nomes dos meses em português (posição 1 = Janeiro, 12 = Dezembro)
meses = [
    "", "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
    "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
]

# 3. Identificação do separador e divisão da string
if "/" in data_input:
    partes = data_input.split("/")
elif "-" in data_input:
    partes = data_input.split("-")
else:
    partes = []

# 4. Verificação do formato (deve ter exatamente 3 partes numéricas)
if len(partes) != 3 or not (partes[0].isdigit() and partes[1].isdigit() and partes[2].isdigit()):
    print("\n❌ Formato inválido! Digite no formato DD/MM/AAAA, DD-MM-AAAA ou AAAA-MM-DD.")
else:
    valido = True
    
    # Identifica o padrão pelo tamanho do primeiro elemento
    # Se a 1ª parte tem 4 dígitos, é o padrão ISO: AAAA-MM-DD
    if len(partes[0]) == 4:
        formato_identificado = "AAAA-MM-DD ou AAAA/MM/DD"
        ano = int(partes[0])
        mes = int(partes[1])
        dia = int(partes[2])
    # Se a 3ª parte tem 4 dígitos, é o padrão brasileiro: DD/MM/AAAA ou DD-MM-AAAA
    elif len(partes[2]) == 4:
        formato_identificado = "DD/MM/AAAA ou DD-MM-AAAA"
        dia = int(partes[0])
        mes = int(partes[1])
        ano = int(partes[2])
    else:
        valido = False

    if not valido:
        print("\n❌ Não foi possível reconhecer o ano (deve conter 4 dígitos).")
    else:
        # 5. Validação do Mês
        if mes < 1 or mes > 12:
            print(f"\n❌ Mês inválido ({mes})! O mês deve estar entre 1 e 12.")
        else:
            # Validação do Dia (considerando dias por mês e ano bissexto)
            dias_por_mes = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
            
            # Ajuste para ano bissexto no mês de Fevereiro
            eh_bissexto = (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)
            if eh_bissexto:
                dias_por_mes[2] = 29

            if dia < 1 or dia > dias_por_mes[mes]:
                print(f"\n❌ Dia inválido ({dia}) para o mês de {meses[mes]} de {ano}!")
            else:
                # 6. Exibição do Resultado
                nome_mes = meses[mes]
                print("\n--- Relatório de Interpretação ---")
                print(f"• Formato reconhecido: {formato_identificado}")
                print(f"• Dia:                 {dia:02d}")
                print(f"• Mês:                 {mes:02d} ({nome_mes})")
                print(f"• Ano:                 {ano}")
                print("\n--- Resultado ---")
                print(f"📅 {dia:02d} de {nome_mes} de {ano}")