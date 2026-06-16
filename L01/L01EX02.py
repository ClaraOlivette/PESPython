'''
2 - Peça a idade de uma pessoa. Usando estruturas de decisão, exiba uma mensagem
com a classificação indicativa permitida para essa pessoa:
• Menor que 10 anos: "Você pode assistir apenas a filmes com classificação Livre."
• Entre 10 e 11 anos: "Você pode assistir a filmes com classificação até 10 anos."
• Entre 12 e 13 anos: "Você pode assistir a filmes com classificação até 12 anos."
• Entre 14 e 15 anos: "Você pode assistir a filmes com classificação até 14 anos."
• Entre 16 e 17 anos: "Você pode assistir a filmes com classificação até 16 anos."
• 18 anos ou mais: "Você pode assistir a filmes com classificação até 18 anos."
'''
idade = int(input ("Qual a sua idade?"))
if idade < 10: 
    classificacao = "livre" 
else:
    if idade >= 10 and idade <= 11:
        classificacao = "10 anos" 
    else: 
        if idade >= 12 and idade <= 13:
            classificacao = "12 anos"
        else:
            if idade >= 14 and idade <= 15:
                classificacao = "14 anos"
            else:
                if idade >= 16 and idade <= 17:
                    classificacao = "16 anos"
                else:
                    classificacao = "18 anos"
print (f"Você pode assistir a filmes com classificação de {classificacao}.")

                        