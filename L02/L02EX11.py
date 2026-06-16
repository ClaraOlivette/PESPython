'''
11 - Faça um programa para controlar o caixa de uma cantina. Seu programa deve
solicitar ao usuário o código do produto pedido e a quantidade comprada. Suponha que
para cada compra, apenas um tipo de produto possa ser comprado. O programa deve ser
interrompido caso o usuário digite 0. Para cada compra, seu programa deve exibir na tela
o nome do produto comprado e o valor total da compra. Ao final do programa, deve exibir
o valor total acumulado no caixa. Utilize a seguinte tabela de produtos como referência:
Código Produto Valor
1 Suco R$ 6,00
2 Pão de queijo R$ 3,00
3 Pastel R$ 7,00
4 Salada de frutas R$ 9,00
5 Café com leite R$ 3,50
6 Cappuccino R$ 4,50
7 Iogurte R$ 6,50
8 Água R$ 2,50
'''

total_caixa = 0
codigo = -1

while codigo != 0:
    codigo = int(input("Digite o código do produto (ou 0 para fechar o caixa): "))
    
    if codigo != 0:
        quantidade = int(input("Digite a quantidade comprada: "))
        nome_produto = ""
        preco = 0.0
        
        if codigo == 1:
            nome_produto = "Suco"
            preco = 6.00
        else:
            if codigo == 2:
                nome_produto = "Pão de queijo"
                preco = 3.00
            else:
                if codigo == 3:
                    nome_produto = "Pastel"
                    preco = 7.00
                else:
                    if codigo == 4:
                        nome_produto = "Salada de frutas"
                        preco = 9.00
                    else:
                        if codigo == 5:
                            nome_produto = "Café com leite"
                            preco = 3.50
                        else:
                            if codigo == 6:
                                nome_produto = "Cappuccino"
                                preco = 4.50
                            else:
                                if codigo == 7:
                                    nome_produto = "Iogurte"
                                    preco = 6.50
                                else:
                                    if codigo == 8:
                                        nome_produto = "Água"
                                        preco = 2.50
        
        if preco > 0:
            total_compra = preco * quantidade
            total_caixa = total_caixa + total_compra
            print("Produto:", nome_produto, "| Total desta compra: R$", total_compra)
        else:
            print("Código inválido!")

print("Valor total acumulado no caixa: R$", total_caixa)
