'''
3 - Faça um programa que exiba na tela a contagem iniciando no número 1 e indo até um
número informado pelo usuário. Considere que a contagem pode ser até um número
positivo ou até um número negativo.
'''

fim = int(input("Digite o número final da contagem: "))
atual = 1

if fim >= 1:
    while atual <= fim:
        print(atual)
        atual = atual + 1
else:
    while atual >= fim:
        print(atual)
        atual = atual - 1
        