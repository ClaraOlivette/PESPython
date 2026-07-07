"""
2 – Crie um programa que registrará as notas de um estudante. O programa deve
perguntar ao usuário quantas notas devem ser digitadas e, em seguida, fazer a leitura das
notas e, ao final, exibir todas as notas digitadas na tela.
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

indice = 0 
quantidade = len(notas)
while indice < quantidade:
    print(notas[indice])
    indice = indice + 1