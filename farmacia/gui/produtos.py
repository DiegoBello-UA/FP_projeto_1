import tkinter
from tkinter import ttk


from tkinter import ttk


def criar_aba(pai, produtos, carrinho):
    frame = ttk.Frame(pai)

    colunas = ("codigo", "nome", "categoria", "preco", "stock", "receita")
    tabela = ttk.Treeview(frame, columns=colunas, show="headings")

    for coluna in colunas:
        tabela.heading(coluna, text=coluna.capitalize())
        tabela.column(coluna, width=120)

    for codigo, p in produtos.items():
        tabela.insert("", "end", values=(
            codigo,
            p["nome"],
            p["categoria"],
            "{p['preco']:.2f} €",
            p["stock"], 
            p["receita"],
        )
        )

    tabela.pack(fill="both", expand=True, padx=10, pady=10)
    return frame


