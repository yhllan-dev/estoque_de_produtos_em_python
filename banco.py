

import sqlite3 as sql
def conectar():
    conn=sql.connect("Estoque.db") #cria o banco de dados

    conn.execute("""
    CREATE TABLE IF NOT EXISTS Produtos(
    codigo INTEGER PRiMARY KEY AUTOINCREMENT,
    descricao TEXT NOT NULL,
    preco REAL,
    quantidade INTEGER
    )
    """)

    return conn

def codigo_existe(codigo):
    conn = conectar()
    resultado = conn.execute("SELECT codigo FROM Produtos WHERE CODIGO = ?",(codigo, )).fetchone()
    
    conn.close()
    return resultado is not None

#CRUD
def inserir_produto(descricao, preco, quantidade):
    conn = conectar()
    conn.execute("INSERT INTO produtos (descricao,preco,quantidade) VALUES (?,?,?)",(descricao,preco,quantidade))
    conn.commit()

def alterar_produto(codigo, preco):
    conn= conectar()
    conn.execute("UPDATE Produtos SET preco= ? WHERE codigo= ?", (preco, codigo))
    conn.commit()
    conn.close()


def excluir_produto(codigo):
    conn= conectar()
    conn.execute("DELETE FROM Produtos WHERE codigo= ?",(codigo, ))
    conn.commit()
    conn.close()

def listar_produtos():
    conn= conectar()
    lista_produtos=conn.execute("SELECT * FROM Produtos ORDER BY DESCRICAO").fetchall()
    conn.close()
    return lista_produtos
