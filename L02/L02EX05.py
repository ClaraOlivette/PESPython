'''
5 - Faça um programa que exiba na tela a tabuada de um número informado pelo
usuário. Vamos supor que o número informado seja o 2, então o programa deve exibir o
seguinte resultado na tela:
Tabuada do número 2
2 x 1 = 2
2 x 2 = 4
2 x 3 = 6
2 x 4 = 8
2 x 5 = 10
2 x 6 = 12
2 x 7 = 14
2 x 8 = 16
2 x 9 = 18
2 x 10 = 20
'''

tabuada = int(input("Digite o número para ver a tabuada: "))
print("Tabuada do número", tabuada)

contador = 1
while contador <= 100:
    resultado = tabuada * contador
    print(tabuada, "x", contador, "=", resultado)
    contador = contador + 1
    