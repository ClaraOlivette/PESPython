'''
7 - Implemente um programa para calcular sua média final em uma determinada unidade
curricular. O programa deve solicitar ao usuário a quantidade de notas, o valor para cada
uma das notas e exibir, ao final, a média aritmética simples e informar se o(a) estudante
está Aprovado ou Reprovado. Considere que a média mínima para a aprovação é 6.
'''

qtd_notas = int(input("Quantas notas deseja digitar? "))
soma_notas = 0
contador = 1

while contador <= qtd_notas:
    nota = float(input("Digite a nota " + str(contador) + ": "))
    soma_notas = soma_notas + nota
    contador = contador + 1

media = soma_notas / qtd_notas
print("Sua média final foi:", media)

if media >= 6:
    print("Estudante: Aprovado(a)")
else:
    print("Estudante: Reprovado(a)")
    