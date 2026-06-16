'''
4 - Implemente um algoritmo que exiba na tela os números pares de 0 até um número
digitado pelo usuário. Dica: você pode utilizar o operador módulo (%) ou contar de 2 em 2.
'''

limite = int(input("Digite um número limite: "))
numero = 0

while numero <= limite:
    print(numero)
    numero = numero + 2
    