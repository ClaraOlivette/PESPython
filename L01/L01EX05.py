'''
5 - Determinador de Temperatura: Solicite a temperatura do dia (em ºC). Dependendo da
temperatura informada, exiba a mensagem apropriada conforme abaixo:
• Menos de 10 ºC: “Está muito frio! Use roupas quentes.”;
• De 10 ºC até 20 ºC (inclusive): “Frio. Vista-se bem!”;
• Acima de 20 ºC até 25 ºC (inclusive): “Temperatura agradável.”;
• Acima de 25 ºC até 30 ºC (inclusive): “Está ficando quente!”;
• Acima de 30 ºC: “Está muito quente! Fique hidratado.”.
Obs.: o algoritmo deve aceitar temperaturas com valores decimais (ex.: 20,5 ºC, 25,8 ºC
etc.).
'''
temperatura = float(input("Qual a temperatura de hoje em graus celsius (ºC)?"))
if temperatura < 10:
    print ("Está muito frio! Use roupas quentes.")
else:
    if temperatura >= 10 and temperatura <= 20:
        print ("Frio. Vista-se bem!")
    else:
        if temperatura > 20 and temperatura <= 25:
            print ("Temperatura agradável.")
        else:
            if temperatura > 25 and temperatura <= 30:
                print ("Está ficando quente!")
            else:
                if temperatura > 30:
                    print ("Está muito quente! Fique hidratado.")
