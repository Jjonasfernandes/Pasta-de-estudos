import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

limpar_tela()
print("=== SISTEMA DE VOTAÇÃO ===\n")

# 1. Dicionário com a lista de candidatos (Opção: Nome)
candidatos = {
    1: "João",
    2: "Maria",
    3: "Pedro"
}

# 2. Dicionário para armazenar os votos zerados
votos = {
    1: 0,
    2: 0,
    3: 0
}

# 3. Laço de repetição para registrar os votos (While True)
while True:
    print("--- Opções de Voto ---")
    for numero, nome in candidatos.items():
        print(f"{numero} - {nome}")
    print("0 - Encerrar votação")
    
    opcao = input("\nDigite o número do seu voto: ").strip()
    
    # Valida se o usuário digitou um número inteiro
    if not opcao.isdigit():
        limpar_tela()
        print("❌ Entrada inválida! Digite apenas o número do candidato.\n")
        continue
    
    voto = int(opcao)
    
    # Condição de encerramento
    if voto == 0:
        break
    
    # Registra o voto se o número for um candidato válido
    if voto in votos:
        votos[voto] += 1
        limpar_tela()
        print(f"✅ Voto computado para {candidatos[voto]}!\n")
    else:
        limpar_tela()
        print("❌ Candidato inexistente! Tente novamente.\n")

# 4. Processamento dos Resultados
limpar_tela()
total_votos = sum(votos.values())

print("=== RESULTADO DA VOTAÇÃO ===\n")

if total_votos == 0:
    print("Nenhum voto foi registrado.")
else:
    # Determina o vencedor (quem recebeu mais votos)
    # max() analisa as chaves do dicionário 'votos' baseado no seu valor (votos.get)
    numero_vencedor = max(votos, key=votos.get)
    nome_vencedor = candidatos[numero_vencedor]
    votos_vencedor = votos[numero_vencedor]
    
    # Verifica empate
    maior_qtd_votos = max(votos.values())
    empate = list(votos.values()).count(maior_qtd_votos) > 1

    if empate:
        print("🏆 Vencedor: Ouve um EMPATE no primeiro lugar!")
    else:
        print(f"🏆 Vencedor: {nome_vencedor}")
        
    print(f"🗳️  Total de votos computados: {total_votos}\n")
    
    # 5. Exibição do percentual e contagem individual
    print("--- Percentual por Candidato ---")
    for numero, nome in candidatos.items():
        qtd = votos[numero]
        percentual = (qtd / total_votos) * 100
        print(f"• {nome}: {qtd} voto(s) ({percentual:.2f}%)")