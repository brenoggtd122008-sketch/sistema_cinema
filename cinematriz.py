cinema = [["A1", "A2", "A3", "A4"], ["B1", "B2", "B3", "B4"], ["C1", "C2", "C3", "C4"], ["D1", "D2", "D3", "D4"]]

assentos_escolhidos = []
while True:
    print("\n[COMANDOS]\n")
    print(F"[1] - Ver Mapa do Cinema\n[2] - Realizar Pedido\n[3] - Gerenciar Pedidos\n[4] - Finalizar Bilheteria\n")

    cmd_digito_1 = input("Comando -->  ")

    total_conta = 0
    pedido_dados = []

    match cmd_digito_1:

        case "1":
            print()

            for i in range(4):
                for v in range(4):
                    print(F"[{cinema[i][v]}]", end="")
                print()

        case "2":
            while True:
                print(F"\n[1] - Escolher Assento\n[2] - Finalizar Pedido\n[3] - Cancelar Pedido\n")
                cmd_pedido_2 = input("Comando -->  ")

                match cmd_pedido_2:
                    
                    case "1":
                        digite_assento = input("\nDigite o assento desejado -->  ").upper()
                        encontrado = False

                        if digite_assento in assentos_escolhidos or digite_assento in pedido_dados:
                            print("\nEsse Assento já foi escolhido!\n")
                            continue

                        for i in range(4):
                            for v in range(4):
                                if digite_assento == cinema[i][v] and cinema[i][v] != "X":
                                    encontrado = True

                                    total_conta += 25.00
                                    pedido_dados.append(digite_assento)
                                    
                                    print("\nAssento escohido com sucesso!\n")

                        if not encontrado:
                            print("\nAssento Inexistente\n")

                    case "2":
                        if total_conta == 0:
                            print("\nNenhum pedido feito ainda!\n")

                        else:
                            for i in pedido_dados:
                                assentos_escolhidos.append(i)
                            pedido_dados.sort()

                            for i in range(4):
                                for v in range(4):
                                    if cinema[i][v] in pedido_dados:
                                        cinema[i][v] = "X"

                            with open("relatorio_vendas.txt", "a") as final_pedido:
                                final_pedido.write("(Assentos Escolhidos) -->")

                                for i in pedido_dados:
                                    final_pedido.write(F" {i} ")

                                final_pedido.write(F"\nValor total do pedido: {total_conta:.2f}\n\n")
                            break

                    case "3":
                        print("\nPedido Cancelado\n")
                        break

                    case _:
                        print("\nComando Inexistente\n")

        case "3":
            with open("relatorio_vendas.txt", "r") as final_pedido:
                print(F"\n{final_pedido.read()}\n")

        case "4":
            open("relatorio_vendas.txt", "w").close()
            break

        case _:
            print("\nComando Inexistente!\n")
