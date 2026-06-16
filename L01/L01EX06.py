'''
6 - Jogo do Pedra, Papel, Tesoura. Solicite as escolhas do jogador 1 e do jogador 2
(“pedra”, “papel” ou “tesoura”). Use condicionais para determinar quem ganhou:
• Pedra ganha de tesoura, tesoura ganha de papel, papel ganha de pedra.
• Exiba uma mensagem como “Jogador 1 venceu!” ou “Empate!”.
'''
jogador1 = (input ("Jogador 1, escolha entre pedra, papel ou tesoura. Qual sua jogada?"))
jogador2 = (input ("Jogador 2, escolha entre pedra, papel ou tesoura. Qual sua jogada?"))
if jogador1 == "Pedra" and jogador2 == "Papel":
    print ("Parabéns, jogador 2 ganhou!")
else:
    if jogador1 == "Pedra" and jogador2 == "Tesoura":
        print ("Parabéns, jogador 1 ganhou!")
    else:
        if jogador1 == "Pedra" and jogador2 == "Pedra":
            print ("Empate!")
        else:
            if jogador1 == "Papel" and jogador2 == "Pedra": 
                print ("Parabéns, jogador 1 ganhou!")
            else:
                if jogador1 == "Papel" and jogador2 == "Tesoura":
                    print ("Parabéns, jogador 2 ganhou!")
                else:
                    if jogador1 == "Papel" and jogador2 == "Papel":
                        print ("Empate!")
                    else:
                        if jogador1 == "Tesoura" and jogador2 == "Papel":
                            print ("Parabéns, jogador 1 ganhou!")
                        else: 
                            if jogador1 == "Tesoura" and jogador2 == "Pedra":
                                print ("Parabéns, jogador 2 ganhou!")
                            else:
                                if jogador1 == "Tesoura" and jogador2 == "Tesoura":
                                    print ("Empate!")