'''
12 - Implemente um programa que funcione como uma calculadora entre dois números
informados. Seu programa deve exibir um menu que solicite a operação a ser realizada
entre dois números (adição, subtração, divisão e multiplicação) e os dois números a
serem utilizados no cálculo. Se o usuário digitar uma opção inválida, deve alertar o
usuário e exibir o menu novamente. Utilize um menu, como o abaixo, no seu programa:
Menu
-------
1 - Adição
2 - Subtração
3 - Divisão
4 - Multiplicação
0 - Sair
Digite a opção:
Alguns desses exercícios são de autoria do professor e outros foram selecionados pelo no
livro Introdução à Programação com Python de Nilo Ney Coutinho Menezes. Para mais
exercícios, consulte os capítulos 3 e 4 do livro.
'''

opcao = -1

while opcao != 0:
    print(" MENU ")
    print ("-------")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Divisão")
    print("4 - Multiplicação")
    print("0 - Sair")
    opcao = int(input("Digite a opção: "))
    
    if opcao == 0:
        print("Saindo do programa...")
    else:
        if opcao == 1 or opcao == 2 or opcao == 3 or opcao == 4:
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
            
            if opcao == 1:
                print("Resultado:", num1 + num2)
            else:
                if opcao == 2:
                    print("Resultado:", num1 - num2)
                else:
                    if opcao == 3:
                        if num2 != 0:
                            print("Resultado:", num1 / num2)
                        else:
                            print("Erro: Não é possível dividir por zero!")
                    else:
                        if opcao == 4:
                            print("Resultado:", num1 * num2)
        else:
            print("Opção inválida! Tente novamente.")
            