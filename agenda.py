agenda = []

while True:
    print("\n=== Agenda ===")
    print("1 - Adicionar contato")
    print("2 - Listar contatos")
    print("3 - Buscar contato")
    print("4 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        nome = input("Nome: ").strip()
        telefone = input("Telefone: ").strip()
        agenda.append({"nome": nome, "telefone": telefone})
        print("✅ Contato adicionado!")

    elif opcao == "2":
        if agenda:
            print("\n--- Contatos ---")
            for contato in agenda:
                print(f"{contato['nome']} - {contato['telefone']}")
        else:
            print("Agenda vazia.")

    elif opcao == "3":
        busca = input("Digite o nome para buscar: ").strip().lower()
        encontrados = [c for c in agenda if busca in c['nome'].lower()]
        if encontrados:
            for contato in encontrados:
                print(f"{contato['nome']} - {contato['telefone']}")
        else:
            print("Nenhum contato encontrado.")

    elif opcao == "4":
        print("Saindo da agenda...")
        break

    else:
        print("Opção inválida. Tente novamente.")
