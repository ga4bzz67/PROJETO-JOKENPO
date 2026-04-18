import time 
import os 

while True:

    print("---- JOKENPO ----")
    time.sleep(1)
    print("1. Player VS Player")
    print("2. Player VS CPU")
    print("3. CPU VS CPU")
    time.sleep(1)
    while True:
        entrada = input("ESCOLHA UM MODO DE JOGO: ")

        if entrada == "1" or entrada == "2" or entrada == "3":
            gamemode = int(entrada)
        else:
            print("OPÇÃO INVÁLIDA")
            continue

        placarP1 = 0
        placarP2 = 0
       
        while True:
            if gamemode == 1:
                nomePlayer1 = input("Digite o nick do player 1: ")
                time.sleep(1)
                nomePlayer2 = input("Digite o nick do player 2: ")
                time.sleep(1)
                while True:
                    print("Vamos começar!")
                    time.sleep(1)
                    print("1. PEDRA")
                    print("2. TESOURA")
                    print("3. PAPEL")

                    while True:
                        time.sleep(1)
                        player1 = int(input(f"{nomePlayer1}, DIGITE UM NÚMERO DE 1 A 3: "))
                        if 1 <= player1 <= 3:
                            break
                        else:
                            print("JOGADA INVÁLIDA!")
                    os.system('cls' if os.name == 'nt' else 'clear')
                    while True:
                        player2 = int(input(f"{nomePlayer2}, DIGITE UM NÚMERO DE 1 A 3: "))
                        if 1 <= player2 <= 3:
                            break
                        else:
                            print("JOGADA INVÁLIDA!")
                    if player1 == player2:
                        time.sleep(1)
                        if player1 == 1:
                            jogada1 = "PEDRA"
                        elif player1 == 2:
                            jogada1 = "TESOURA"
                        else:
                            jogada1 = "PAPEL"

                        if player2 == 1:
                            jogada2 = "PEDRA"
                        elif player2 == 2:
                            jogada2 = "TESOURA"
                        else:
                            jogada2 = "PAPEL"
                        print(f"{nomePlayer1} escolheu {jogada1}")
                        print(f"{nomePlayer2} escolheu {jogada2}")
                        time.sleep(1)
                        print("EMPATE")
                    elif (player1 == 1 and player2 == 2) or \
                        (player1 == 2 and player2 == 3) or \
                        (player1 == 3 and player2 == 1):
                        time.sleep(1)
                        if player1 == 1:
                            jogada1 = "PEDRA"
                        elif player1 == 2:
                            jogada1 = "TESOURA"
                        else:
                            jogada1 = "PAPEL"

                        if player2 == 1:
                            jogada2 = "PEDRA"
                        elif player2 == 2:
                            jogada2 = "TESOURA"
                        else:
                            jogada2 = "PAPEL"
                        time.sleep(1)
                        print(f"{nomePlayer1} escolheu {jogada1}")
                        print(f"{nomePlayer2} escolheu {jogada2}")
                        time.sleep(1)
                        print(f"{nomePlayer1} VENCEU!")
                        placarP1 += 1
                    else:
                        time.sleep(1)
                        if player1 == 1:
                            jogada1 = "PEDRA"
                        elif player1 == 2:
                            jogada1 = "TESOURA"
                        else:
                            jogada1 = "PAPEL"

                        if player2 == 1:
                            jogada2 = "PEDRA"
                        elif player2 == 2:
                            jogada2 = "TESOURA"
                        else:
                            jogada2 = "PAPEL"
                        print(f"{nomePlayer1} escolheu {jogada1}")
                        print(f"{nomePlayer2} escolheu {jogada2}")
                        time.sleep(1)
                        print(f"{nomePlayer2} VENCEU!")
                        placarP2 += 1
                    time.sleep(1)
                    print(f"PLACAR: {nomePlayer1} |{placarP1} x {placarP2}| {nomePlayer2}")

                    while True:
                        time.sleep(1)
                        opcao = input("DIGITE 'CONTINUAR' OU 'SAIR': ").lower()

                        if opcao == "continuar" or opcao == "sair":
                            break
                        else:
                            print("OPÇÃO INVÁLIDA!")

                    if opcao == "sair":
                        print("FIM DE JOGO")
                        time.sleep(1)
                        print(f"PLACAR FINAL: {nomePlayer1} |{placarP1} x {placarP2}| {nomePlayer2}")
                        time.sleep(1)
                        print("Obrigado Por Jogar!")
                        print("Desenvolvido por Gabriel Leonel e Gabriel Bachmann")
                        break
                break

            elif gamemode == 2:
                nomePlayer1 = input("Digite o nick do player 1: ")
                time.sleep(1)
                while True:
                    print("1. PEDRA")
                    print("2. TESOURA")
                    print("3. PAPEL")
                    
                    while True:
                        time.sleep(1)
                        player1 = int(input(f"{nomePlayer1}, DIGITE UM NÚMERO DE 1 A 3: "))
                        if 1 <= player1 <= 3:
                            break
                        else:
                            print("JOGADA INVÁLIDA!")
                    
                    import random
                    player2 = random.randint(1, 3)
                    
                    if player2 == 1:
                        time.sleep(1)
                        print("A CPU ESCOLHEU 'PEDRA'")
                    elif player2 == 2:
                        time.sleep(1)
                        print("A CPU ESCOLHEU 'TESOURA'")
                    else:
                        time.sleep(1)
                        print("A CPU ESCOLHEU 'PAPEL'")
                    if player1 == player2:
                        time.sleep(1)
                        print("EMPATE")
                    elif (player1 == 1 and player2 == 2) or \
                        (player1 == 2 and player2 == 3) or \
                        (player1 == 3 and player2 == 1):
                        time.sleep(1)
                        print(f"{nomePlayer1} VENCEU!")
                        placarP1 += 1
                    else:
                        time.sleep(1)
                        print("CPU VENCEU!")
                        placarP2 += 1
                    time.sleep(1)
                    print(f"PLACAR: {nomePlayer1} |{placarP1} x {placarP2}| CPU")

                    while True:
                        time.sleep(1)
                        opcao = input("DIGITE 'CONTINUAR' OU 'SAIR': ").lower()

                        if opcao == "continuar" or opcao == "sair":
                            break
                        else:
                            print("OPÇÃO INVÁLIDA!")

                    if opcao == "sair":
                        print("FIM DE JOGO")
                        time.sleep(1)
                        print(f"PLACAR FINAL: {nomePlayer1} |{placarP1} x {placarP2}| CPU")
                        time.sleep(1)
                        print("Obrigado Por Jogar!")
                        print("Desenvolvido por Gabriel Leonel e Gabriel Bachmann")
                        break
                break
            
            elif gamemode == 3:
                print("1. PEDRA")
                print("2. TESOURA")
                print("3. PAPEL")

                import random

                player1 = random.randint(1, 3)

                if player1 == 1:
                    time.sleep(1)
                    print("A CPU 1 ESCOLHEU 'PEDRA'")
                elif player1 == 2:
                    time.sleep(1)
                    print("A CPU 1 ESCOLHEU 'TESOURA'")
                else:
                    time.sleep(1)
                    print("A CPU 1 ESCOLHEU 'PAPEL'")

                player2 = random.randint(1, 3)

                if player2 == 1:
                    time.sleep(1)
                    print("A CPU 2 ESCOLHEU 'PEDRA'")
                elif player2 == 2:
                    time.sleep(1)
                    print("A CPU 2 ESCOLHEU 'TESOURA'")
                else:
                    time.sleep(1)
                    print("A CPU 2 ESCOLHEU 'PAPEL'")

                if player1 == player2:
                    time.sleep(1)
                    print("EMPATE")
                elif (player1 == 1 and player2 == 2) or \
                    (player1 == 2 and player2 == 3) or \
                    (player1 == 3 and player2 == 1):
                    time.sleep(1)
                    print("CPU 1 VENCEU!")
                    placarP1 += 1
                else:
                    time.sleep(1)
                    print("CPU 2 VENCEU!")
                    placarP2 += 1
                time.sleep(1)
                print(f"PLACAR: CPU 1 |{placarP1} x {placarP2}| CPU 2 ")

                while True:
                    time.sleep(1)
                    opcao = input("DIGITE 'CONTINUAR' OU 'SAIR': ").lower()

                    if opcao == "continuar" or opcao == "sair":
                        break
                    else:
                        print("OPÇÃO INVÁLIDA!")

                if opcao == "sair":
                    print("FIM DE JOGO")
                    time.sleep(1)
                    print(f"PLACAR FINAL: CPU 1 |{placarP1} x {placarP2}| CPU 2")
                    time.sleep(1)
                    print("Obrigado Por Jogar!")
                    print("Desenvolvido por Gabriel Leonel e Gabriel Bachmann")
                    break

        break
    break
