import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

# Dicionário principal para armazenar os produtos
# Estrutura: { "nome_produto": {"preco": float, "quantidade": int} }
estoque = {}

while True:
    print("=== GERENCIADOR DE ESTOQUE - SUPERMERCADO ===\n")
    print("1 - Cadastrar produto")
    print("2 - Excluir produto")
    print("3 - Listar estoque")
    print("4 - Relatório e Estatísticas (Mais caro, mais barato, totais)")
    print("5 - Sair")
    
    opcao = input("\nEscolha uma opção: ").strip()
    
    # -------------------------------------------------------------------
    # 1. CADASTRAR PRODUTO
    # -------------------------------------------------------------------
    if opcao == "1":
        limpar_tela()
        print("--- Cadastrar Novo Produto ---")
        nome = input("Nome do produto: ").strip()
        
        if not nome:
            limpar_tela()
            print(" O nome do produto não pode ser vazio!\n")
            continue
            
        # Garante a busca sem diferenciar maiúsculas/minúsculas
        nome_existente = None
        for k in estoque.keys():
            if k.lower() == nome.lower():
                nome_existente = k
                break

        if nome_existente:
            limpar_tela()
            print(f" O produto '{nome_existente}' já está cadastrado!\n")
            continue

        # Validação do preço
        try:
            preco = float(input("Preço unitário (R$): ").replace(",", "."))
            if preco < 0:
                raise ValueError
        except ValueError:
            limpar_tela()
            print(" Preço inválido! Digite um valor numérico positivo.\n")
            continue

        # Validação da quantidade
        try:
            quantidade = int(input("Quantidade em estoque: "))
            if quantidade < 0:
                raise ValueError
        except ValueError:
            limpar_tela()
            print(" Quantidade inválida! Digite um número inteiro não negativo.\n")
            continue

        # Armazena o produto
        estoque[nome] = {
            "preco": preco,
            "quantidade": quantidade
        }
        
        limpar_tela()
        print(f" Produto '{nome}' cadastrado com sucesso!\n")

    # -------------------------------------------------------------------
    # 2. EXCLUIR PRODUTO
    # -------------------------------------------------------------------
    elif opcao == "2":
        limpar_tela()
        print("--- Excluir Produto ---")
        busca = input("Digite o nome do produto a remover: ").strip()
        
        produto_chave = None
        for nome in estoque.keys():
            if nome.lower() == busca.lower():
                produto_chave = nome
                break
                
        if produto_chave:
            del estoque[produto_chave]
            limpar_tela()
            print(f"  Produto '{produto_chave}' removido do estoque!\n")
        else:
            limpar_tela()
            print(f" Produto '{busca}' não encontrado!\n")

    # -------------------------------------------------------------------
    # 3. LISTAR ESTOQUE
    # -------------------------------------------------------------------
    elif opcao == "3":
        limpar_tela()
        print("=== PRODUTOS NO ESTOQUE ===")
        
        if not estoque:
            print("\n📭 O estoque está vazio.")
        else:
            for i, (nome, dados) in enumerate(estoque.items(), start=1):
                subtotal = dados["preco"] * dados["quantidade"]
                print(f"\n{i}. Produto:    {nome}")
                print(f"   Preço:      R$ {dados['preco']:.2f}")
                print(f"   Quantidade: {dados['quantidade']} un.")
                print(f"   Subtotal:   R$ {subtotal:.2f}")
                print("-" * 35)
                
        input("\nPressione Enter para voltar ao menu...")
        limpar_tela()

    # -------------------------------------------------------------------
    # 4. RELATÓRIO E ESTATÍSTICAS
    # -------------------------------------------------------------------
    elif opcao == "4":
        limpar_tela()
        print("=== RELATÓRIO DE ESTOQUE ===\n")
        
        if not estoque:
            print("📭 Nenhum produto cadastrado para gerar estatísticas.")
        else:
            # Produto mais caro e mais barato (baseado no preço unitário)
            produto_mais_caro = max(estoque.items(), key=lambda item: item[1]["preco"])
            produto_mais_barato = min(estoque.items(), key=lambda item: item[1]["preco"])
            
            # Valor total do estoque (Preço * Quantidade de cada item)
            valor_total_estoque = sum(dados["preco"] * dados["quantidade"] for dados in estoque.values())
            
            # Média simples dos preços unitários
            soma_precos = sum(dados["preco"] for dados in estoque.values())
            media_precos = soma_precos / len(estoque)

            print(f" Produto mais caro:   {produto_mais_caro[0]} (R$ {produto_mais_caro[1]['preco']:.2f})")
            print(f" Produto mais barato: {produto_mais_barato[0]} (R$ {produto_mais_barato[1]['preco']:.2f})")
            print(f" Média dos preços:    R$ {media_precos:.2f}")
            print(f" Valor total em estoque: R$ {valor_total_estoque:.2f}")

        input("\nPressione Enter para voltar ao menu...")
        limpar_tela()

    # -------------------------------------------------------------------
    # 5. SAIR
    # -------------------------------------------------------------------
    elif opcao == "5":
        limpar_tela()
        print("Encerrando o sistema do supermercado... Até logo! ")
        break

    # Opção inválida
    else:
        limpar_tela()
        print(" Opção inválida! Escolha um número de 1 a 5.\n")