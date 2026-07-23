import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

# Lista com os 20 times do Brasileirão 2025
times_nomes = [
    "Botafogo", "Palmeiras", "Flamengo", "Fortaleza", "Internacional",
    "São Paulo", "Corinthians", "Bahia", "Cruzeiro", "Vasco da Gama",
    "Vitória", "Atlético-MG", "Fluminense", "Grêmio", "Juventude",
    "Red Bull Bragantino", "Santos", "Mirassol", "Sport", "Ceará"
]

# Dicionário para armazenar as estatísticas de cada time
tabela = {}

limpar_tela()
print("=== REGISTRO DE ESTATÍSTICAS - BRASILEIRÃO 2025 ===\n")
print("Por favor, insira os dados do campeonato para cada um dos 20 times.\n")

TOTAL_JOGOS = 38  # O campeonato brasileiro possui 38 rodadas

for i, nome_time in enumerate(times_nomes, start=1):
    print(f"--------------------------------------------------")
    print(f"[{i}/20] CADASTRO DE DADOS: {nome_time.upper()}")
    print(f"--------------------------------------------------")
    
    # 1. Validação de Vitórias, Empates e Derrotas (Soma obrigatoriamente 38)
    while True:
        try:
            vitorias = int(input("Quantidade de VITÓRIAS: "))
            empates = int(input("Quantidade de EMPATES: "))
            derrotas = int(input("Quantidade de DERROTAS: "))
            
            if vitorias < 0 or empates < 0 or derrotas < 0:
                print("❌ Os valores não podem ser negativos! Tente novamente.\n")
                continue
                
            soma_jogos = vitorias + empates + derrotas
            if soma_jogos != TOTAL_JOGOS:
                print(f"❌ A soma de V ({vitorias}) + E ({empates}) + D ({derrotas}) é igual a {soma_jogos}.")
                print(f"   A soma total deve ser EXATAMENTE de {TOTAL_JOGOS} jogos! Tente novamente.\n")
            else:
                break
        except ValueError:
            print("❌ Entrada inválida! Digite apenas números inteiros.\n")

    # 2. Entrada de Gols Feitos (GP) e Sofridos (GC)
    while True:
        try:
            gp = int(input("Gols Pró (feitos): "))
            gc = int(input("Gols Contra (sofridos): "))
            if gp < 0 or gc < 0:
                print("❌ A quantidade de gols não pode ser negativa! Tente novamente.\n")
                continue
            break
        except ValueError:
            print("❌ Entrada inválida! Digite apenas números inteiros.\n")

    # 3. Entrada de Cartões
    while True:
        try:
            cartoes_amarelos = int(input("Cartões AMARELOS: "))
            cartoes_vermelhos = int(input("Cartões VERMELHOS: "))
            if cartoes_amarelos < 0 or cartoes_vermelhos < 0:
                print("❌ A quantidade de cartões não pode ser negativa! Tente novamente.\n")
                continue
            break
        except ValueError:
            print("❌ Entrada inválida! Digite apenas números inteiros.\n")

    # 4. Cálculos Estatísticos
    pontos = (vitorias * 3) + (empates * 1)
    saldo_gols = gp - gc
    
    # Aproveitamento (%) = (Pontos Obtidos / Pontos Máximos Posíveis) * 100
    pontos_maximos = TOTAL_JOGOS * 3
    aproveitamento = (pontos / pontos_maximos) * 100

    # Armazena os dados no dicionário
    tabela[nome_time] = {
        "pontos": pontos,
        "vitorias": vitorias,
        "empates": empates,
        "derrotas": derrotas,
        "gp": gp,
        "gc": gc,
        "sg": saldo_gols,
        "aproveitamento": aproveitamento,
        "amarelos": cartoes_amarelos,
        "vermelhos": cartoes_vermelhos
    }
    
    print(f"✅ Dados de {nome_time} registrados com sucesso!\n")

# 5. Ordenação do Campeonato (Critérios: 1º Pontos, 2º Vitórias, 3º Saldo de Gols)
tabela_ordenada = sorted(
    tabela.items(),
    key=lambda item: (item[1]["pontos"], item[1]["vitorias"], item[1]["sg"]),
    reverse=True
)

# 6. Exibição da Tabela Final
limpar_tela()
print("=========================================================================================================")
print("                                  TABELA FINAL - BRASILEIRÃO 2025                                        ")
print("=========================================================================================================")
# Cabeçalho formatado
print(f"{'Pos':<4} | {'Time':<20} | {'Pts':<5} | {'V':<3} | {'E':<3} | {'D':<3} | {'GP':<4} | {'GC':<4} | {'SG':<5} | {'Aprov (%)':<8}")
print("-" * 105)

for pos, (time, dados) in enumerate(tabela_ordenada, start=1):
    print(
        f"{pos:<4} | "
        f"{time:<20} | "
        f"{dados['pontos']:<5} | "
        f"{dados['vitorias']:<3} | "
        f"{dados['empates']:<3} | "
        f"{dados['derrotas']:<3} | "
        f"{dados['gp']:<4} | "
        f"{dados['gc']:<4} | "
        f"{dados['sg']:<5} | "
        f"{dados['aproveitamento']:<8.1f}"
    )

print("=" * 105)

# 7. Apuração dos Destaques Finais
campeao = tabela_ordenada[0][0]
rebaixados = [tabela_ordenada[-2][0], tabela_ordenada[-1][0]]

# Encontra destaques individuais
mais_vermelhos = max(tabela.items(), key=lambda item: item[1]["vermelhos"])
mais_amarelos = max(tabela.items(), key=lambda item: item[1]["amarelos"])
maior_saldo = max(tabela.items(), key=lambda item: item[1]["sg"])
melhor_aproveitamento = max(tabela.items(), key=lambda item: item[1]["aproveitamento"])

# Exibição do Resumo
print("\n================================ RESUMO DO CAMPEONATO ===================================")
print(f"🏆 CAMPEÃO:              {campeao} ({tabela[campeao]['pontos']} pts)")
print(f"🚨 REBAIXADOS (Z-2):       {rebaixados[0]} e {rebaixados[1]}")
print(f"📊 MELHOR APROVEITAMENTO: {melhor_aproveitamento[0]} ({melhor_aproveitamento[1]['aproveitamento']:.1f}%)")
print(f"⚽ MAIOR SALDO DE GOLS:    {maior_saldo[0]} ({maior_saldo[1]['sg']} de saldo)")
print(f"🟨 MAIS CARTÕES AMARELOS: {mais_amarelos[0]} ({mais_amarelos[1]['amarelos']} cartões)")
print(f"🟥 MAIS CARTÕES VERMELHOS: {mais_vermelhos[0]} ({mais_vermelhos[1]['vermelhos']} cartões)")
print("=========================================================================================")