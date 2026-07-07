"""
7 – Utilizando como base o exercício 6, implemente dois novos recursos: um para
informar a maior nota cadastrada e outro para informar a menor nota cadastrada. Caso
não existam notas cadastradas, seu programa deve informar “Erro: não há notas
cadastradas”. Crie um menu, conforme abaixo, para permitir a interação com o seu
programa:
Notas
-----
1 - Cadastrar
2 - Excluir
3 - Listar
4 - Calcular média
5 – Mostrar maior nota
6 – Mostrar menor nota
0 - Sair
Opção:
"""

import os

notas = []

opcao = 1

while opcao != 0:

    print("Notas")
    print("-----")
    print("1 - Cadastrar")
    print("2 - Excluir")
    print("3 - Listar")
    print("4 - Calcular média")
    print("5 - Mostar maior nota")
    print("6 - Mostrar menor nota")
    print("0 - Sair")

    opcao = int(input("Opção: "))

    os.system("clear")

    if opcao == 1:

        nota = float(input("Digite a nota: "))
        notas.append(nota)
        os.system("clear")

    if opcao == 2:

        indice = int(input("Digite o índice da nota que deseja excluir: "))

        if indice < len(notas) and indice >= 0:
            notas.pop(indice)

        else:
            print("Índice inválido")
        os.system("clear")

    if opcao == 3:

        if len(notas) == 0:
            print("Erro: não há notas cadastradas")

        else:
            for elemento in notas:
                print(elemento)
        input ()
        os.system("clear")

    if opcao == 4:

        if len(notas) > 0:

            soma = 0

            for elemento in notas:
                soma = soma + elemento

            media = soma / len(notas)

            print("Média:", media)

            if media >= 6:
                print("Aprovado")

            else:
                print("Reprovado")

        else:
            print("Erro: não há notas cadastradas")
        input ()
        os.system("clear")

    if opcao == 5:

        if len(notas) > 0:

            maior = notas[0]

            for elemento in notas:

                if elemento > maior:
                    maior = elemento
            print("Maior nota:", maior)

        else:
            print("Erro: não há notas cadastradas")
        input ()
        os.system("clear")

    if opcao == 6:

        if len(notas) > 0:

            menor = notas[0]

            for elemento in notas:

                if elemento < menor:
                    menor = elemento

            print("Menor nota:", menor)

        else:
            print("Erro: não há notas cadastradas")
        input ()
        os.system("clear")