"""
4 – Faça um algoritmo que solicite ao usuário a quantidade de cidades que devem ser
cadastradas em uma lista. Em seguida, faça a leitura das cidades e imprima o resultado
na tela. Ao final, solicite ao usuário o nome de uma cidade para ser removida, faça a
remoção dela e imprima a lista novamente.
"""

import os

cidades = []

quantidade_cidades = int(input("Digite a quantidade de cidades que deseja cadastrar: "))

indice = 0
while indice < quantidade_cidades:
    cidade = (input("Digite a cidade: "))
    cidades.append(cidade)
    indice = indice + 1

print ()

os.system("clear")

print ("Essas são as cidades cadastradas:")

indice = 0 
while indice < quantidade_cidades:
    print(cidades[indice])
    indice = indice + 1

input ()

os.system("clear")

print ("Você precisa excluir uma cidade.")
excluida = input("Digite o nome da cidade que deseja excluir: ")

if excluida in cidades:
    print("Cidade encontrada, excluindo...")
    cidades.remove(excluida)

    print()
    print("Essas são as cidades cadastradas:")
    indice = 0
    while indice < len(cidades):
        print(cidades[indice])
        indice = indice + 1
else:
    print("Essa cidade não está cadastrada.")