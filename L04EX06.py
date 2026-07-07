"""
6 – Elabore um programa que funcionará como um cadastro notas de um estudante. Seu
programa deve permitir que notas sejam cadastradas ou removidas (através do seu
índice, pois podem haver notas repetidas), conforme a solicitação do usuário. Também
deve ser possível exibir a lista com todas as notas cadastradas, porém, o programa deve
avisar o usuário caso a lista esteja vazia. O programa também deve ter uma opção para
calcular a média do aluno e exibir sua situação (aprovado se média for maior ou igual a 6
e reprovado, caso contrário). Crie um menu, conforme abaixo, para permitir a interação
com o seu programa:
Notas
-----
1 - Cadastrar
2 - Excluir
3 - Listar
4 - Calcular média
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
            print("Lista vazia")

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
            print("Não existem notas cadastradas")
        input ()
        os.system("clear")