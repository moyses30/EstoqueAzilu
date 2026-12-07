import tkinter as tk
import pyodbc


# criar banco de dados

dados_conexao = (
    "DRIVER={SQLite3 ODBC Driver};"
    "Database=EstoqueAzilu.db;"
)
conexao = pyodbc.connect(dados_conexao)
cursor = conexao.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS Estoque (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    Produto TEXT,
    Valor REAL,
    Quantidade INTEGER
)
""")

conexao.commit()

janela = tk.Tk()
janela.title("Estoque Azilu")
#janela.rowconfigure(0,weight=1)
# fg muda a cor da letra bg muda o fundo, width Altura, height = lagura
#coloumnspan ocupa mais de um coluna
# stick = NSEW aumenta a caixa para todos os ladow

nome_produto_texto=  tk.Label(text = "Nome do Produto",fg ='black', bg ='orange',width=30,height=2).grid(row=0,column=0)
nome_produto = tk.Entry()
nome_produto.grid(row=0,column=1,padx=5)

# fg muda a cor da letra bg muda o fundo, width Altura
valor_produto=tk.Label(
    text = "Valor do Produto" ,
    fg ='black',
    bg ='orange',
    width=30,height=2).grid(row=1, column=0,columnspan=1) # fg muda a cor da letra bg muda o fundo, width Altura
valor_produto = tk.Entry()
valor_produto.grid(row=1,column=1)


quantidade_texto=  tk.Label(text = "Quantidade",fg ='black', bg ='orange',width=30,height=2).grid(row=3,column=0)
quantidade= tk.Entry()
quantidade.grid(row=3,column=1)


# print(caixa_texto.get('1.0',END))
# print(nome_produto.get())
# print(valor_produto.get())
# rint(quantidade.get())
# rint('produto adicionado com sucesso')
def adicionar_produto ():
    cursor.execute("""
        INSERT INTO Estoque (Produto,Valor,Quantidade) 
        VALUES(?,?,?)""",
        (nome_produto.get(),valor_produto.get(),quantidade.get())
    )
    conexao.commit()

    #deletar caixa de texto
    caixa_texto.delete("1.0", tk.END)
    #escreve na caixa de texto
    caixa_texto.insert("1.0",f"{nome_produto.get()} adicionado com sucesso! ")



botao_adicionar= tk.Button(text="Adiconar produto",command=adicionar_produto ,width=20).grid(row=4, column=0)

def deletar_produto():
    if len(nome_produto.get()) < 2 :
        caixa_texto.delete("1.0", tk.END)
        # escreve na caixa de texto
        caixa_texto.insert("1.0", f"{nome_produto.get()} Ops, você digitou o produto errado! ")
        return
    # deletar produto:

    cursor.execute(f'''
    DELETE FROM Estoque
    WHERE Produto = ?
''')
    cursor.commit()

    caixa_texto.delete("1.0", END)
    # escreve na caixa de texto
    caixa_texto.insert("1.0", f"{nome_produto.get()} deletado com sucesso! ")
botao_deletar= tk.Button(text="Deletar produto", command=deletar_produto, width=20).grid(row=5, column=0)


def registrar_uso ():
    if len(nome_produto.get()) < 2 :
        caixa_texto.delete("1.0", tk.END)
        # escreve na caixa de texto
        caixa_texto.insert("1.0", f"{nome_produto.get()} Produto Invalido! ")

    #consumir produto
    cursor.execute(f'''
    UPDATE Estoque
    SET Quantidade = Quantidade -{quantidade.get()}
    WHERE Produto="{nome_produto.get()}"
''')
    caixa_texto.delete("1.0", tk.END)
    # escreve na caixa de texto
    caixa_texto.insert("1.0", f"{nome_produto.get()} foi consumido com sucesso,em {quantidade.get()}unidades. ")

    cursor.commit()
botao_registar_uso= tk.Button(text="Registrar uso ", command=registrar_uso,width=20).grid(row=6, column=0)


def procurar_produto():
    produto = nome_produto.get()
    if len(produto) < 2:
        caixa_texto.delete("1.0", tk.END)
     # escreve na caixa de texto
        caixa_texto.insert("1.0", f"{nome_produto.get()} Produto Invalido! ")
    #Procuar produto

    cursor.execute("SELECT * FROM Estoque WHERE Produto = ?", produto)
    valores = cursor.fetchall()
    texto = ""
    for produto,valor,quantidade in valores :
        texto = texto + f"""
            Produto:{produto}
            Valor:{valor}
            Quantidade :{quantidade}
"""
    if texto == "":
        texto ="Produto não encontrado"


    caixa_texto.delete("1.0",tk.END)
     # escreve na caixa de texto
    caixa_texto.insert("1.0",texto)


botao_procurar_produto= tk.Button(text="Procurar Produto", command=procurar_produto,width=20).grid(row=7, column=0)

caixa_texto = tk.Text(width=50 , height=5)
caixa_texto.grid(row=8,column=0,sticky='nswe', padx=5)
janela.mainloop()

cursor.close()
conexao.close()