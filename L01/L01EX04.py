'''
4 - Solicite ao usuário um superpoder entre três opções: “força”, “velocidade” ou “voo”.
Use estruturas de decisão para exibir uma frase que diga qual super-herói você seria com
base na escolha:
• Se escolher “força”: exiba “Você seria o Hulk!”;
• Se escolher “velocidade”: exiba “Você seria o Flash!”;
• Se escolher “voo”: exiba “Você seria o Superman!”.
'''
superpoder = (input ("Escolha um superpoder entre as trẽs opções: Força, Velocidade ou Voo. Qual seu superpoder?"))
if superpoder == "Força":
    superheroi = "Hulk"
else:
    if superpoder == "Velocidade":
        superheroi = "Flash" 
    else:
        if superpoder == "Voo":
            superheroi = "Superman"
print (f"Você seria o {superheroi}.")