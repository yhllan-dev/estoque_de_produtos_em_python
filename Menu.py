colunas=70
from banco import inserir_produto, listar_produtos, excluir_produto, alterar_produto, codigo_existe
def menu():
    while True:
        print(colunas * "=")
        print("1 - para Adicionar Produto.")
        print("2 - para Listar Produtos.")
        print("3 - para Excluir Produto.")
        print("4 - para Alterar Produto.")
        print(colunas * "=")
        print("S - para Sair")
        print(colunas * "=")
        opcao = input("Digite a opção Desejada: ").strip().upper()

        if opcao == '1':
            descricao= input("Digite o nome do produto: ").strip().upper()
            preco= float(input("Digite o Preço do Produto: "))
            if preco <= 0: ###tratamento de erro para preço negativo
                 
                 print("Preço invalido!!!")
                 break
            quantidade= int(input("Digite a quantidade do Produto: "))
            if quantidade <0: ###tratamento de erro para quantidade negativa
                 print("Quantidade Invalida!!!")
                 break


            inserir_produto(descricao,preco,quantidade)
            print("Produto cadastrado.")

        elif opcao =='2':
            produtos=listar_produtos()
            for tupla_p in produtos:
                print(f"Descrição: {tupla_p[1]} - Quantidade: {tupla_p[3]} - Preço: R${tupla_p[2]:.2f} - Codigo: {tupla_p[0]}")
        
        elif opcao == '3':
            codigo= int(input("Digite o Codigo do produto a ser Excluido: "))
            if not codigo_existe(codigo):
                print("Codigo Invalido!!!")
                continue
            excluir_produto(codigo)
            print("Produto Excluido.")
        
        
        elif opcao == '4':
            codigo=int(input("Digite o Codigo do Produto a ser Alterado: "))
            preco=float(input("Digite o Valor a ser alterado: "))
            alterar_produto(codigo,preco)
            print("Valor do Produto Alterado com Sucesso.")
 
        elif opcao =='S':
            break

        else:
            print("Opção Invalida!!!")

menu()