'''
6 - Modifique o programa anterior de forma que o usuário também digite o início e o fim da
tabuada, em vez de começar iniciar no 1 e terminar no 10.
'''

tabuada = int(input("Digite o número da tabuada: "))
inicio = int(input("Digite o início: "))
fim = int(input("Digite o fim: "))

contador = inicio
while contador <= fim:
    resultado = tabuada * contador
    print(tabuada, "x", contador, "=", resultado)
    contador = contador + 1
    