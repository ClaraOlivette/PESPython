"""
1 – Implemente um algoritmo com uma lista de nomes de bairros de Garopaba. O nome
do primeiro bairro deve ser adicionado manualmente (no próprio programa), em seguida,
deve ser solicitado ao usuário para cadastrar o nome de mais 5 bairros. Ao final, o
programa deve exibir o nome de todos os bairros cadastrados na tela.
"""
import os

bairros = []

print ("Faça uma lista com os nomes de 6 bairros de Garopaba!")
print ("Eu te ajudo, vou colocar o primeiro:")

input ()

os.system("clear")

bairros.append ("Centro")

print ("1- Centro")
print ("2- ")
print ("3- ")
print ("4- ")
print ("5- ")
print ("6- ")

input ()

print ("Quais são os outros nomes que você tem em mente?")

input ()

indice = 0 
while indice < 5:
    bairro = input("Digite o nome do bairro: ")
    bairros.append(bairro)
    indice = indice + 1

input ()

os.system("clear")

print ("Essa é a lista com os nomes de 6 bairros de Garopaba:")

indice = 0
while indice < 6:

  print (bairros[indice])
  indice += 1