'''
Exercício 10: Implemente um algoritmo que solicite ao usuário a
quantidade de salgados consumidos na cantina e o valor do
salgado (considere que todos possuem o mesmo preço). Solicite
também ao usuário a quantidade de sucos consumida e o valor
do suco (considere, também, que todos possuem o mesmo
preço). Em seguida, exiba o valor total da compra.
'''

qtd_slg = int (input ("Quantos salgados você comprou?")) # qtd_slg: Quantidades de salgados comprados
preco_slg = int (input ("Qual o preço do salgado?")) # preco_slg: Preço do salgado
qtd_suco = int (input ("Quantos sucos você comprou?")) # qtd_suco: Quantidades de sucos comprados
preco_suco = int (input ("Qual o preço do suco?")) # preco_suco: Preço do suco
total_slg = qtd_slg * preco_slg # total_slg: Preço total dos salgados 
total_suco = qtd_suco * preco_suco # total_suco: Preço total dos sucos
total = total_slg + total_suco # total: Preço total da compra
print ("O valor total da sua compra foi de", total)
