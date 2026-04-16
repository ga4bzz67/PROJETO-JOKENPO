while True:

    print("---- JOKENPOOO ----")
    print("1. Player VS Player")
    print("2. Player VS CPU")
    print("3. CPU VS CPU")

    while True:
        gamemode = int(input("ESCOLHA UM MODO DE JOGO: "))
        placarP1 = 0
        placarP2 = 0

        while True:
            if gamemode == 1:
                print("1. PEDRA")
                print("2. TESOURA")
                print("3. PAPEL")

                while True:
                    player1 = int(input("PLAYER 1, DIGITE UM NÚMERO DE 1 A 3: "))
                    if 1 <= player1 <= 3:
                        break
                    else:
                        print("JOGADA INVÁLIDA!")

                while True:
                    player2 = int(input("PLAYER 2, DIGITE UM NÚMERO DE 1 A 3: "))
                    if 1 <= player2 <= 3:
                        break
                    else:
                        print("JOGADA INVÁLIDA!")

                if player1 == player2:
                    print("EMPATE")
                elif (player1 == 1 and player2 == 2) or \
                    (player1 == 2 and player2 == 3) or \
                    (player1 == 3 and player2 == 1):
                    print("PLAYER 1 VENCEU!")
                    placarP1 += 1
                else:
                    print("PLAYER 2 VENCEU!")
                    placarP2 += 1

                print(f"PLACAR: PLAYER 1 |{placarP1} x {placarP2}| PLAYER 2")

                while True:
                    opcao = input("DIGITE 'CONTINUAR' OU 'SAIR': ").lower()

                    if opcao == "continuar" or opcao == "sair":
                        break
                    else:
                        print("OPÇÃO INVÁLIDA!")

                if opcao == "sair":
                    print("FIM DE JOGO")
                    print(f"PLACAR FINAL: JOGADOR 1 |{placarP1} x {placarP2}| JOGADOR 2")
                    break
            elif gamemode == 2:
                print("1. PEDRA")
                print("2. TESOURA")
                print("3. PAPEL")
                
                while True:
                    player1 = int(input("PLAYER 1, DIGITE UM NÚMERO DE 1 A 3: "))
                    if 1 <= player1 <= 3:
                        break
                    else:
                        print("JOGADA INVÁLIDA!")
                
                import random
                player2 = random.randint(1, 3)

                if player2 == 1:
                    print("A CPU ESCOLHEU 'PEDRA'")
                elif player2 == 2:
                    print("A CPU ESCOLHEU 'TESOURA'")
                else:
                    print("A CPU ESCOLHEU 'PAPEL'")
                if player1 == player2:
                    print("EMPATE")
                elif (player1 == 1 and player2 == 2) or \
                    (player1 == 2 and player2 == 3) or \
                    (player1 == 3 and player2 == 1):
                    print("PLAYER 1 VENCEU!")
                    placarP1 += 1
                else:
                    print("CPU VENCEU!")
                    placarP2 += 1

                print(f"PLACAR: PLAYER 1 |{placarP1} x {placarP2}| CPU")

                while True:
                    opcao = input("DIGITE 'CONTINUAR' OU 'SAIR': ").lower()

                    if opcao == "continuar" or opcao == "sair":
                        break
                    else:
                        print("OPÇÃO INVÁLIDA!")

                if opcao == "sair":
                    print("FIM DE JOGO")
                    print(f"PLACAR FINAL: JOGADOR 1 |{placarP1} x {placarP2}| CPU")
                    break
            
            elif gamemode == 3:
                print("1. PEDRA")
                print("2. TESOURA")
                print("3. PAPEL")

                import random

                player1 = random.randint(1, 3)

                if player1 == 1:
                    print("A CPU 1 ESCOLHEU 'PEDRA'")
                elif player1 == 2:
                    print("A CPU 1 ESCOLHEU 'TESOURA'")
                else:
                    print("A CPU 1 ESCOLHEU 'PAPEL'")

                player2 = random.randint(1, 3)

                if player2 == 1:
                    print("A CPU 2 ESCOLHEU 'PEDRA'")
                elif player2 == 2:
                    print("A CPU 2 ESCOLHEU 'TESOURA'")
                else:
                    print("A CPU 2 ESCOLHEU 'PAPEL'")

                if player1 == player2:
                    print("EMPATE")
                elif (player1 == 1 and player2 == 2) or \
                    (player1 == 2 and player2 == 3) or \
                    (player1 == 3 and player2 == 1):
                    print("CPU 1 VENCEU!")
                    placarP1 += 1
                else:
                    print("CPU 2 VENCEU!")
                    placarP2 += 1

                print(f"PLACAR: CPU 1 |{placarP1} x {placarP2}| CPU 2 ")

                while True:
                    opcao = input("DIGITE 'CONTINUAR' OU 'SAIR': ").lower()

                    if opcao == "continuar" or opcao == "sair":
                        break
                    else:
                        print("OPÇÃO INVÁLIDA!")

                if opcao == "sair":
                    print("FIM DE JOGO")
                    print(f"PLACAR FINAL: CPU 1 |{placarP1} x {placarP2}| CPU 2")
                    break

            else:
                print("OPÇÃO INVÁLIDA")
                break
        break
    break