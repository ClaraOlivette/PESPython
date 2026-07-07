"""
3 – Utilizando como base o exercício anterior, faça com seu programa exiba uma saída
formatada da forma exibida abaixo (abaixo é utilizado com exemplo com 3 notas). Você
deve fazer isso de duas formas: com while e com for.
Exibição com while:
Nota: 9.0
Nota: 7.5
Nota: 8.0
Exibição com for:
Nota: 9.0
Nota: 7.5
Nota: 8.0
"""

import os

notas = []

quantidade_notas = int(input("Digite a quantidade de notas que deseja cadastrar: "))

indice = 0
while indice < quantidade_notas:
    nota = float(input("Digite a nota: "))
    notas.append(nota)
    indice = indice + 1

print ()

os.system("clear")

print ("Essas são suas notas:")

print ("Exibição com while:")
indice = 0 
while indice < quantidade_notas:
    print(notas[indice])
    indice = indice + 1

print ()

print ("Exibição com for:")
for elemento in notas:
    print(elemento)