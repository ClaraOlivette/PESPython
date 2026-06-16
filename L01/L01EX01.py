'''
1 - Solicite o valor total de uma compra. Se o valor for maior ou igual a 100, exiba "Você
ganhou um cupom de desconto!". Caso contrário, exiba "Continue comprando para
ganhar um cupom de desconto!".
'''
valor = int(input("Qual o valor total da sua compra?"))
if valor >= 100:
    print ("Parabéns, Você ganhou um cupom de desconto!")
else:
    print ("Continue comprando para ganhar um cupom de desconto.")
