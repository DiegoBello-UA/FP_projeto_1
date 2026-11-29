# GRUPO: ...

# Desenvolvam o trabalho neste ficheiro.
# Podem criar outros ficheiros e importá-los aqui.

import sys
from dados import ler_produtos
from gui import app


def main():
    if len(sys.argv) > 1:
        ficheiro = sys.argv[1]
    else:
        ficheiro = "farmacia/produtos.txt"


    produtos = ler_produtos(ficheiro)
    app.iniciar(produtos)


if __name__ == "__main__":
    main()