"""
5 – Crie um programa que funcionará como um cadastro de Amigos Próximos no
Instagram. Seu programa deve permitir que amigos sejam cadastrados ou removidos,
conforme a solicitação do usuário. Também deve ser possível exibir a lista com todos os
amigos cadastrados, porém, o programa deve avisar o usuário caso a lista esteja vazia.
Crie um menu, conforme abaixo, para permitir a interação com o seu programa:
Amigos Próximos
---------------
1 - Cadastrar
2 - Excluir
3 - Listar
0 - Sair
Opção:
"""

import os

amigos = []

opcao = 1

while opcao != 0:

    print("Amigos Próximos")
    print("---------------")
    print("1 - Cadastrar")
    print("2 - Excluir")
    print("3 - Listar")
    print("0 - Sair")

    opcao = int(input("Opção: "))

    os.system("clear")

    if opcao == 1:

        nome = input("Digite o nome do amigo: ")
        amigos.append(nome)
        os.system("clear")

    if opcao == 2:

        nome = input("Digite o nome do amigo para excluir: ")

        if nome in amigos:
            amigos.remove(nome)

        else:
            print("Amigo não encontrado")
        os.system("clear")

    if opcao == 3:

        if len(amigos) == 0:
            print("Lista vazia")

        else:
            for elemento in amigos:
                print(elemento)
        input ()
        os.system("clear")
    