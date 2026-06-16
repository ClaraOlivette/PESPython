'''
Exercício 09: Implemente um algoritmo que solicite ao usuário a
quantidade de salgados consumidos na cantina e o valor do
salgado (considere que todos possuem o mesmo preço).
Lembre-se que o preço é um número de ponto flutuante e não
um inteiro. Em seguida, exiba o valor total da compra.
'''

qtd_slg = int (input ("Quantos salgados você comprou?")) # qtd_slg: Quantidades de salgados comprados
preco_slg = int (input ("Qual o preço do salgado?")) # preco_slg: Preço do salgado
total = qtd_slg * preco_slg # total: Preço total da compra
print ("O total da sua compra foi de R$", total)
