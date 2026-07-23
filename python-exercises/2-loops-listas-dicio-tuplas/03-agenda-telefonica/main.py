import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

# Dicionário principal para armazenar a agenda
# Estrutura: { "nome_contato": {"telefone": "...", "email": "..."} }
agenda = {}

while True:
    print("=== AGENDA TELEFÔNICA ===\n")
    print("1 - Adicionar contato")
    print("2 - Buscar contato")
    print("3 - Atualizar contato")
    print("4 - Remover contato")
    print("5 - Listar todos os contatos")
    print("6 - Encerrar")
    
    opcao = input("\nEscolha uma opção: ").strip()
    
    # -------------------------------------------------------------------
    # 1. ADICIONAR CONTATO
    # -------------------------------------------------------------------
    if opcao == "1":
        limpar_tela()
        print("--- Adicionar Novo Contato ---")
        nome = input("Digite o nome: ").strip()
        
        if not nome:
            limpar_tela()
            print("❌ O nome não pode ser vazio!\n")
            continue
            
        # Verifica se o contato já existe (para evitar sobrescrever sem querer)
        if nome.lower() in [k.lower() for k in agenda.keys()]:
            limpar_tela()
            print(f"❌ O contato '{nome}' já existe na agenda!\n")
            continue
            
        telefone = input("Digite o telefone: ").strip()
        email = input("Digite o e-mail: ").strip()
        
        # Salva o contato usando o nome como chave
        agenda[nome] = {
            "telefone": telefone,
            "email": email
        }
        
        limpar_tela()
        print(f"✅ Contato '{nome}' adicionado com sucesso!\n")

    # -------------------------------------------------------------------
    # 2. BUSCAR CONTATO
    # -------------------------------------------------------------------
    elif opcao == "2":
        limpar_tela()
        print("--- Buscar Contato ---")
        busca = input("Digite o nome para buscar: ").strip()
        
        encontrado = False
        for nome, dados in agenda.items():
            if nome.lower() == busca.lower():
                print("\n📌 Contato Encontrado:")
                print(f"• Nome:     {nome}")
                print(f"• Telefone: {dados['telefone']}")
                print(f"• E-mail:   {dados['email']}")
                encontrado = True
                break
                
        if not encontrado:
            print(f"\n❌ Contato '{busca}' não foi encontrado.")
            
        input("\nPressione Enter para voltar ao menu...")
        limpar_tela()

    # -------------------------------------------------------------------
    # 3. ATUALIZAR CONTATO
    # -------------------------------------------------------------------
    elif opcao == "3":
        limpar_tela()
        print("--- Atualizar Contato ---")
        busca = input("Digite o nome do contato que deseja atualizar: ").strip()
        
        contato_chave = None
        for nome in agenda.keys():
            if nome.lower() == busca.lower():
                contato_chave = nome
                break
                
        if contato_chave:
            print(f"\nAtualizando dados de '{contato_chave}':")
            novo_tel = input("Novo telefone (pressione Enter para manter o atual): ").strip()
            novo_email = input("Novo e-mail (pressione Enter para manter o atual): ").strip()
            
            if novo_tel:
                agenda[contato_chave]["telefone"] = novo_tel
            if novo_email:
                agenda[contato_chave]["email"] = novo_email
                
            limpar_tela()
            print(f"✅ Contato '{contato_chave}' atualizado com sucesso!\n")
        else:
            limpar_tela()
            print(f"❌ Contato '{busca}' não encontrado!\n")

    # -------------------------------------------------------------------
    # 4. REMOVER CONTATO
    # -------------------------------------------------------------------
    elif opcao == "4":
        limpar_tela()
        print("--- Remover Contato ---")
        busca = input("Digite o nome do contato a remover: ").strip()
        
        contato_chave = None
        for nome in agenda.keys():
            if nome.lower() == busca.lower():
                contato_chave = nome
                break
                
        if contato_chave:
            del agenda[contato_chave]
            limpar_tela()
            print(f"🗑️  Contato '{contato_chave}' removido com sucesso!\n")
        else:
            limpar_tela()
            print(f"❌ Contato '{busca}' não encontrado!\n")

    # -------------------------------------------------------------------
    # 5. LISTAR TODOS OS CONTATOS
    # -------------------------------------------------------------------
    elif opcao == "5":
        limpar_tela()
        print("=== LISTA DE CONTATOS ===")
        
        if not agenda:
            print("\n📭 A agenda está vazia.")
        else:
            for i, (nome, dados) in enumerate(agenda.items(), start=1):
                print(f"\n{i}. Nome: {nome}")
                print(f"   Telefone: {dados['telefone']}")
                print(f"   E-mail:   {dados['email']}")
                print("-" * 30)
                
        input("\nPressione Enter para voltar ao menu...")
        limpar_tela()

    # -------------------------------------------------------------------
    # 6. ENCERRAR PROGRAMA
    # -------------------------------------------------------------------
    elif opcao == "6":
        limpar_tela()
        print("Saindo da agenda telefônica... Até logo! 👋")
        break

    # Opção inválida
    else:
        limpar_tela()
        print("❌ Opção inválida! Escolha um número de 1 a 6.\n")