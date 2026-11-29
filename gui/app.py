import tkinter as tk
from tkinter import ttk     # widgets mais bonitos, não esquecer de meter depois
from gui import carrinho


def iniciar(produtos):
    jan = tk.Tk()
    jan.title("Farmácia")
    jan.geometry("1500x800")

    meu_carrinho = {}       # cria um dicionário vazio para o carrinho

    abas = ttk.Notebook(jan)        
    abas.pack(fill="both", expand=True)

    aba_carrinho = carrinho.criar_aba(abas, produtos, meu_carrinho)
    abas.add(aba_carrinho, text="Carrinho")

    jan.mainloop()