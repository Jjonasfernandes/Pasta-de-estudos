import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

# Limpeza de tela e cabeçalho (acho assim mais bonito)
limpar_tela()
print("===== RANKING DE FREQUÊNCIA DE PALAVRAS =====\n")

# Entrada de dados 
print("Digite seu texto (pressione Enter para finalizar):")
texto = input("> ").strip()  # o .strip() remove espaços extras da primeira ou última palavra

if not texto:
    print("\n Nenhum texto foi informado!")
else:
    # Limpeza do texto: converte para minúsculas
    texto_minusculo = texto.lower()

    # Removendo de pontuações 
    pontuacoes = "!@#$%^&*()_+-=[]{}|;:',.<>/?\\\"~`"
    texto_limpo = ""

    for caractere in texto_minusculo:
        if caractere not in pontuacoes: # "not in" avalia se o caractere não faz parte da intring de pontuações, ou sej, se é letra, número ou umespaço 
            texto_limpo += caractere  #se a condição for verdareira, esse caractere é concatenado no fim da lista "caractere", que começou vazia

    # Separa o texto em uma lista de palavras
    palavras = texto_limpo.split()

    # Contagem de frequência 
    frequencia = {}

    for palavra in palavras:
        if palavra in frequencia:
            frequencia[palavra] += 1
        else:
            frequencia[palavra] = 1

    # Conversão do dicionário para uma Lista de Tuplas: (palavra, quantidade)
    # Isso facilita a ordenação manual sem precisar de bibliotecas externas
    lista_frequencia = []
    for palavra, qtd in frequencia.items():
        lista_frequencia.append((palavra, qtd))

    # Ordenação (Bubble Sort) em ordem decrescente de frequência
    # Compara a quantidade (posição 1 da tupla) de cada elemento
    tamanho = len(lista_frequencia)
    for i in range(tamanho):
        for j in range(0, tamanho - i - 1):
            # Se o elemento atual for menor que o próximo, troca de posição
            if lista_frequencia[j][1] < lista_frequencia[j + 1][1]:
                lista_frequencia[j], lista_frequencia[j + 1] = lista_frequencia[j + 1], lista_frequencia[j]

    # Exibição do Resultado
    print("\n--- Ranking de Palavras ---")
    for palavra, qtd in lista_frequencia:
        print(f"{palavra} -> {qtd}")