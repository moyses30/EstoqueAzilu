import tkinter as tk
import pyodbc
from tkinter import ttk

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




def adicionar_produto ():
    produto = nome_produto.get().strip()
    if len(produto) < 2 :

        caixa_texto.delete("1.0", tk.END)

        caixa_texto.insert(
            "1.0",
            "Digite um nome de produto válido!"
        )
        caixa_texto.delete("1.0", tk.END)

        caixa_texto.insert("1.0", f"{produto} já está cadastrado ")
    cursor.execute("""
        INSERT INTO Estoque (Produto,Valor,Quantidade) 
        VALUES(?,?,?)""",
        (produto,valor_produto.get(),quantidade.get())# caso de error mudar produto para nome_produto.get
    )
    conexao.commit()

    #deletar caixa de texto
    caixa_texto.delete("1.0", tk.END)
    #escreve na caixa de texto
    caixa_texto.insert("1.0",f"{produto} adicionado com sucesso! ")





def deletar_produto():
    if len(nome_produto.get()) < 2 :
        caixa_texto.delete("1.0", tk.END)
        # escreve na caixa de texto
        caixa_texto.insert("1.0", f"{nome_produto.get()} Ops, você digitou o produto errado! ")
        return
    # deletar produto:

    cursor.execute(f'''
    DELETE FROM Estoque
    WHERE Produto = "{nome_produto.get()}"
''')
    cursor.commit()

    caixa_texto.delete("1.0", tk.END)
    # escreve na caixa de texto
    caixa_texto.insert("1.0", f"{nome_produto.get()} deletado com sucesso! ")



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



def procurar_produto():
    produto = nome_produto.get().strip()
    if len(produto) < 2:
        caixa_texto.delete("1.0", tk.END)
     # escreve na caixa de texto
        caixa_texto.insert("1.0", f'{produto} Produto Invalido! ')
    #Procuar produto

    cursor.execute(f"SELECT * FROM Estoque WHERE Produto ='{produto}'")
    valores = cursor.fetchall()
    texto = ""
    for id_produto, produto,valor,quantidade in valores :
        texto = texto + f"""
            id_produto:{id_produto}
            Produto:{produto}
            Valor:{valor}
            Quantidade :{quantidade}
"""
    #if texto == "":
       # texto =f'Produto {produto}, não encontrado'


    caixa_texto.delete("1.0",tk.END)
     # escreve na caixa de texto
    caixa_texto.insert("1.0",texto)




janela = tk.Tk()
janela.title("Estoque Azilu")
janela.geometry("750x550")
janela.configure(bg="#f2f4f7")


# ==========================
# ESTILOS
# ==========================

COR_PRIMARIA = "#1F4E79"
COR_FUNDO = "#f2f4f7"
COR_FRAME = "#FFFFFF"

fonte_label = ("Segoe UI", 11)
fonte_entry = ("Segoe UI", 11)
fonte_titulo = ("Segoe UI", 18, "bold")

# ==========================
# FRAME PRINCIPAL
# ==========================

frame = tk.Frame(
    janela,
    bg=COR_FRAME,
    padx=25,
    pady=25,
    bd=1,
    relief="solid"
)

frame.place(relx=0.5, rely=0.5, anchor="center")

# ==========================
# TÍTULO
# ==========================

titulo = tk.Label(
    frame,
    text="📦 Controle de Estoque Azilu",
    font=fonte_titulo,
    fg=COR_PRIMARIA,
    bg=COR_FRAME
)

titulo.grid(row=0, column=0, columnspan=2, pady=(0, 20))

# ==========================
# CAMPOS
# ==========================

tk.Label(
    frame,
    text="Nome do Produto",
    font=fonte_label,
    bg=COR_FRAME
).grid(row=1, column=0, sticky="w", pady=5)

nome_produto = tk.Entry(
    frame,
    width=35,
    font=fonte_entry
)
nome_produto.grid(row=1, column=1, pady=5)

tk.Label(
    frame,
    text="Valor do Produto",
    font=fonte_label,
    bg=COR_FRAME
).grid(row=2, column=0, sticky="w", pady=5)

valor_produto = tk.Entry(
    frame,
    width=35,
    font=fonte_entry
)
valor_produto.grid(row=2, column=1, pady=5)

tk.Label(
    frame,
    text="Quantidade",
    font=fonte_label,
    bg=COR_FRAME
).grid(row=3, column=0, sticky="w", pady=5)

quantidade = tk.Entry(
    frame,
    width=35,
    font=fonte_entry
)
quantidade.grid(row=3, column=1, pady=5)

# ==========================
# BOTÕES
# ==========================

frame_botoes = tk.Frame(frame, bg=COR_FRAME)
frame_botoes.grid(row=4, column=0, columnspan=2, pady=20)

btn_style = {
    "width": 15,
    "height": 2,
    "bg": COR_PRIMARIA,
    "fg": "white",
    "font": ("Segoe UI", 10, "bold")
}

tk.Button(
    frame_botoes,
    text="Adicionar",
    command=adicionar_produto,
    **btn_style
).grid(row=0, column=0, padx=5, pady=5)

tk.Button(
    frame_botoes,
    text="Deletar",
    command= deletar_produto,
    **btn_style
).grid(row=0, column=1, padx=5, pady=5)

tk.Button(
    frame_botoes,
    text="Registrar Uso",
    command=registrar_uso,
    **btn_style
).grid(row=1, column=0, padx=5, pady=5)

tk.Button(
    frame_botoes,
    text="Procurar",
    command= procurar_produto,
    **btn_style
).grid(row=1, column=1, padx=5, pady=5)

# ==========================
# ÁREA DE STATUS
# ==========================

tk.Label(
    frame,
    text="Mensagens do Sistema",
    bg=COR_FRAME,
    font=("Segoe UI", 10, "bold")
).grid(row=5, column=0, columnspan=2)

caixa_texto = tk.Text(
    frame,
    width=60,
    height=8,
    font=("Consolas", 10)
)

caixa_texto.grid(
    row=6,
    column=0,
    columnspan=2,
    pady=10
)

janela.mainloop()


cursor.close()
conexao.close()