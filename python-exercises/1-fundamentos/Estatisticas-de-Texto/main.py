import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

# Limpa a tela e exibe o cabeçalho
limpar_tela()
print("=== ANALISADOR DE TEXTO ===\n")

# Entrada de dados
texto = input("Digite um texto ou frase: ").strip() # o .strip() remove espaços em branco do final 

if not texto:
    print("\nNenhum texto foi digitado!")
else:
    # 3. Variáveis para contagem
    qtd_letras = 0
    qtd_vogais = 0
    qtd_consoantes = 0
    qtd_numeros = 0
    qtd_especiais = 0

    vogais = "aeiouáéíóúâêîôûãõàèìòù"
    especiais = "!@#$%^&*()_+-=[]{}|;:',.<>/?\\\"~`"

    # Análise caractere por caractere
    for caractere in texto:
        caractere_lower = caractere.lower()

        # Verifica se é uma letra
        if caractere.isalpha():
            qtd_letras += 1
            if caractere_lower in vogais:
                qtd_vogais += 1
            else:
                qtd_consoantes += 1
        
        # Verifica se é um dígito numérico
        elif caractere.isdigit():
            qtd_numeros += 1
        
        # Verifica se é um caractere especial (ignora espaços)
        elif caractere in especiais:
            qtd_especiais += 1

    # 5. Análise de Palavras
    # .split() divide o texto nos espaços em branco, gerando uma lista de palavras
    palavras = texto.split()
    qtd_palavras = len(palavras)

    # Identificação da maior e menor palavra
    # Para comparar o tamanho real, removemos a pontuação grudada nas palavras
    palavras_limpas = []
    for p in palavras:
        palavra_filtrada = ""
        for c in p:
            if c.isalnum():  # Mantém apenas letras e números
                palavra_filtrada += c
        if palavra_filtrada:
            palavras_limpas.append(palavra_filtrada)

    # Se houver palavras válidas após a limpeza
    if palavras_limpas:
        maior_palavra = palavras_limpas[0]
        menor_palavra = palavras_limpas[0]

        for p in palavras_limpas:
            if len(p) > len(maior_palavra):
                maior_palavra = p
            if len(p) < len(menor_palavra):
                menor_palavra = p
    else:
        maior_palavra = "N/A"
        menor_palavra = "N/A"

    # 6. Exibição dos Resultados
    print("\n--- Relatório de Análise ---")
    print(f"• Número de palavras:              {qtd_palavras}")
    print(f"• Número de letras:                {qtd_letras}")
    print(f"  └─ Vogais:                       {qtd_vogais}")
    print(f"  └─ Consoantes:                   {qtd_consoantes}")
    print(f"• Quantidade de números:           {qtd_numeros}")
    print(f"• Quantidade de caracteres especiais: {qtd_especiais}")
    print(f"• Maior palavra:                   '{maior_palavra}' ({len(maior_palavra)} letras)")
    print(f"• Menor palavra:                   '{menor_palavra}' ({len(menor_palavra)} letras)")