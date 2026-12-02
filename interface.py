from tkinter import*
from banco import inserir_produto, listar_produtos, excluir_produto, alterar_produto

def cadastrar():
    descricao = entrada_descricao.get().strip().upper()
    preco = float(entrada_preco.get())
    quantidade = int(entrada_qt.get())
    inserir_produto(descricao, preco, quantidade)

def excluir():
    codigo = int(excluir_codigo.get())

    excluir_produto(codigo)

def alterar():
    codigo = int(alterar_codigo.get())
    preco = float(alterar_preco.get())
    alterar_produto(codigo,preco)


def mostrar_produtos():
    caixa_texto.delete("1.0", END)

    produtos = listar_produtos()

    for p in produtos:
        caixa_texto.insert(
            END,
            f"Código: {p[0]} | {p[1]} | R${p[2]:.2f} | Qtde: {p[3]}\n"
        )





janela=Tk()
janela.title("Controle de estoque") 
#####Cadastro de produto na janela#################################
Label(janela, text="Cadastro produto", font=("Arial", 14)).pack()
Label(janela, text="Nome Produto").pack()
entrada_descricao = Entry(janela)
entrada_descricao.pack()

Label(janela, text="Inserir Preço do Produto").pack()
entrada_preco = Entry(janela)
entrada_preco.pack()

Label(janela, text="Quantidade do Produto a ser inserido").pack()
entrada_qt = Entry(janela)
entrada_qt.pack()

Button(janela, text="Cadastrar", command=cadastrar).pack()
#####################################################################
###Excluir Produto na janela############################################
Label(janela, text="Excluir Produto", font=("Arial", 14)).pack()
Label(janela, text="Insira o Codigo do Produto a ser excluido ").pack()
excluir_codigo = Entry(janela)
excluir_codigo.pack()

Button(janela, text="Excluir", command=excluir).pack()
########################################################################
###Alterar na janela######################################################
Label(janela, text="Alterar Produto", font=("Arial", 14)).pack()
Label(janela, text="Insira o Codigo do Produto a ser Alterado ").pack()
alterar_codigo = Entry(janela)
alterar_codigo.pack()

Label(janela, text="Insira o preço para alteração ").pack()
alterar_preco= Entry(janela)
alterar_preco.pack()

Button(janela, text="Alterar", command=alterar).pack()
#############################################################################

###Lista de produtos#############################
caixa_texto = Text(janela, width=60, height=15)
caixa_texto.pack()

Button(
    janela,
    text="Listar Produtos",
    command=mostrar_produtos
).pack()

janela.mainloop()