import tkinter as tk
import sqlite3

# ==========================
# BANCO DE DADOS
# ==========================

conexao = sqlite3.connect("EstoqueAzilu.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Estoque (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    Produto TEXT NOT NULL,
    Valor REAL NOT NULL,
    Quantidade INTEGER NOT NULL
)
""")

conexao.commit()

# ==========================
# JANELA
# ==========================

janela = tk.Tk()
janela.title("Estoque Azilu")
janela.geometry("600x400")

# ==========================
# CAMPOS
# ==========================

tk.Label(
    janela,
    text="Nome do Produto",
    fg="black",
    bg="orange",
    width=30,
    height=2
).grid(row=0, column=0)

nome_produto = tk.Entry(janela)
nome_produto.grid(row=0, column=1, padx=5)

tk.Label(
    janela,
    text="Valor do Produto",
    fg="black",
    bg="orange",
    width=30,
    height=2
).grid(row=1, column=0)

valor_produto = tk.Entry(janela)
valor_produto.grid(row=1, column=1)

tk.Label(
    janela,
    text="Quantidade",
    fg="black",
    bg="orange",
    width=30,
    height=2
).grid(row=2, column=0)

quantidade = tk.Entry(janela)
quantidade.grid(row=2, column=1)

# ==========================
# CAIXA DE TEXTO
# ==========================

caixa_texto = tk.Text(janela, width=50, height=8)
caixa_texto.grid(row=8, column=0, columnspan=2, padx=5, pady=10)

# ==========================
# FUNÇÕES
# ==========================

def adicionar_produto():
    try:
        cursor.execute(
            """
            INSERT INTO Estoque
            (Produto, Valor, Quantidade)
            VALUES (?, ?, ?)
            """,
            (
                nome_produto.get(),
                float(valor_produto.get()),
                int(quantidade.get())
            )
        )

        conexao.commit()

        caixa_texto.delete("1.0", tk.END)
        caixa_texto.insert(
            "1.0",
            f"{nome_produto.get()}\nProduto adicionado com sucesso!"
        )

    except Exception as erro:
        caixa_texto.delete("1.0", tk.END)
        caixa_texto.insert("1.0", f"Erro:\n{erro}")


def procurar_produto():

    cursor.execute(
        "SELECT * FROM Estoque WHERE Produto = ?",
        (nome_produto.get(),)
    )

    resultado = cursor.fetchone()

    caixa_texto.delete("1.0", tk.END)

    if resultado:
        caixa_texto.insert(
            "1.0",
            f"ID: {resultado[0]}\n"
            f"Produto: {resultado[1]}\n"
            f"Valor: R$ {resultado[2]}\n"
            f"Quantidade: {resultado[3]}"
        )
    else:
        caixa_texto.insert("1.0", "Produto não encontrado")


def deletar_produto():

    cursor.execute(
        "DELETE FROM Estoque WHERE Produto = ?",
        (nome_produto.get(),)
    )

    conexao.commit()

    caixa_texto.delete("1.0", tk.END)
    caixa_texto.insert(
        "1.0",
        f"{nome_produto.get()}\nProduto removido com sucesso!"
    )


def registrar_uso():

    cursor.execute(
        """
        UPDATE Estoque
        SET Quantidade = Quantidade - 1
        WHERE Produto = ?
        """,
        (nome_produto.get(),)
    )

    conexao.commit()

    caixa_texto.delete("1.0", tk.END)
    caixa_texto.insert(
        "1.0",
        f"Uso registrado para {nome_produto.get()}"
    )

# ==========================
# BOTÕES
# ==========================

tk.Button(
    janela,
    text="Adicionar produto",
    command=adicionar_produto,
    width=20
).grid(row=3, column=0)

tk.Button(
    janela,
    text="Deletar produto",
    command=deletar_produto,
    width=20
).grid(row=4, column=0)

tk.Button(
    janela,
    text="Registrar uso",
    command=registrar_uso,
    width=20
).grid(row=5, column=0)

tk.Button(
    janela,
    text="Procurar produto",
    command=procurar_produto,
    width=20
).grid(row=6, column=0)

# ==========================
# EXECUÇÃO
# ==========================

janela.mainloop()

conexao.close()