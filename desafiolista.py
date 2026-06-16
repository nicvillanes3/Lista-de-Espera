espera = []
while True:
    print("\nMENU DE ESPERA")
    print("1 - Adicionar cliente")
    print("2 - Chamar próximo cliente")
    print("3 - Desistência")
    print("4 - Mostrar fila")
    print("5 - Fechar restaurante")

    escolha = int(input("Escolha uma opção: "))

    if escolha == 1:
        nome = input("Nome do cliente: ")

        if nome in espera:
            print("Esse cliente já está na fila de espera")
        else:
            espera.append(nome)
            print(nome, "foi adicionado à fila de espera.")

    elif escolha == 2:
        if len(espera) == 0:
            print("Não há ninguém esperando na fila.")
        else:
            cliente = espera.pop(0)
            print("Chamando:", cliente)

    elif escolha == 3:
        nome = input("Desistência: ")

        if nome in espera:
            espera.remove(nome)
            print(nome, "foi removido da fila de espera.")
        else:
            print("Cliente não encontrado na fila de espera.")

    elif escolha == 4:
        if len(espera) == 0:
            print("Não há ninguém na espera.")
        else:
            print("\nFila de espera:")
            for posicao in range(len(espera)):
                print(posicao + 1, "-", espera[posicao])

    elif escolha == 5:
        print("\nRestaurante fechado!")

        print("Clientes restantes na fila:", len(espera))

        if len(espera) > 0:
            print("\nClientes que ficaram sem atendimento:")
            for i in range(len(espera)):
                print(f"{i+1} - {espera[i]}")
        else:
            print("Todos os clientes foram atendidos.")

        break