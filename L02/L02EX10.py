'''
10 - Escreva um programa que leia números inteiros do teclado. O programa deve ler os
números até que o usuário digite 0 (zero). No final da execução, exiba a quantidade de
números digitados, assim como a soma e a média aritmética.
'''

soma = 0
quantidade = 0

numero = int(input("Digite um número inteiro (ou 0 para sair): "))

while numero != 0:
    soma = soma + numero
    quantidade = quantidade + 1
    numero = int(input("Digite o próximo número inteiro (ou 0 para sair): "))

if quantidade > 0:
    media = soma / quantidade
    print("Quantidade de números digitados:", quantidade)
    print("Soma dos números:", soma)
    print("Média aritmética:", media)
else:
    print("Nenhum número válido foi digitado.")
    