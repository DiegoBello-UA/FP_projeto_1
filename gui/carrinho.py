from tkinter import ttk


def criar_aba(pai, produtos, carrinho):             # pai e so a analogia da jan ser antes de abas

    frame = ttk.Frame(pai)
    ttk.Label(frame, text="Teste").pack(pady=50)

    return frame