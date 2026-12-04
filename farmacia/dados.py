from platform import python_version_tuple
import sys
import shutil
import os
from pathlib import Path
from tkinter import ttk
from xxlimited import new

#CONSTANTS
DBNAME = "produtos.csv"



def getCols():
    with open(DBNAME, 'r') as f:
        return next(f).replace("\n","").split(',')

# Lê a base dados a procura das medicinas, devolve um diccionario de diccionarios
def readProducts():
    regs = {}
    columns = getCols()
    with open(DBNAME, 'r') as f:
    #Lista de colunas e os seus nomes e depois, fazer skip dessa linha antes de iterar
        next(f)
        for line in f:
            temp_line = line.replace("\n","")
            cols = temp_line.split(',')
            regs[cols[0]] = {}
            #isto podia ser uma função porque è utilizado duas vezes no projeto, vamos ver
            for i in range(1, len(cols)):
                regs[cols[0]][columns[i]] = cols[i]

    return regs

#Ver se a key ja existe na lista
def checkReps(code):
    products = readProducts()
    if code in products.keys():
        return True
    else:
        return False

#modificar produto, espera un codigo
def modifyProducts(code):

    tempFileName = "temp.csv"

    if not checkReps(code): return False
    lst = readProducts()

    newOne = askData(code, True)
    print(newOne)

    lst[code] = newOne[code]

    #teriamos de reemplazar o arquivo anterior e reescrever a trapalhada toda, ao meu ver
    # Nota importante : *value faz 'unpacking' da lista, ou seja tira,os valores da lista para poder coloca-los como valores solots na
    # lista que estamos a criat
    # a função funciona, adicionar testes posteriormente

    for key, value in lst.items():
        prodList = [key,*value]
        writeProducts(prodList, tempFileName)

    with open(tempFileName,"rb") as src, open(DBNAME,"wb") as temp:
        shutil.copyfileobj(src,temp)

    os.remove(tempFileName)



    return True


#Escreve os elementos de um array no arquivo, devolve verdadeiro ou falso, depende se for possivel ou nao escrever no arquivo
def writeProducts(newOne, file = DBNAME):
    #fazer uma string como todos os elementos em csv
    lineString = ""
    for i in newOne:
        lineString += i + ','
    lineString = lineString[:-1:]
    lineString += '\n'

    with open(file, 'a') as f:
                f.write(lineString)

    return True


#Adicionar produtos, pergunta pelos dados, depois faz checks pra ver se for possivel adicionar, finalmente chama writeProducts
#e devolve o diccionario de proddutos atualizado

def addProducts(code):
    #Confirmar se ha repetições de do codigo
    if checkReps(code): return False
    #Cria uma lista com os dados novos pra colocar no arquivo
    #Eliminar Posteriormente
    newOne = askData(code)

    if writeProducts(newOne): return readProducts()
    else:return False


#Cria uma lista de dados, depende das colunas do arquivo
def askData(code, dicc = False):
    data = []

    data.append(code)
    i = 1
    for col in getCols()[1:]:
        temp = input(col + "?") #TODO: mudar isto quando tkinter for implementado
        data.append(temp)
        i = i + 1


    #se a flag for ativada, transformar os dados num diccionario
    if dicc == True :
        data = convertDictList(data)

    return data


#converte um diccionario numa lista onde a key è o primeiro valor ou viceversa, converte uma lista num diccionario
# onde o primeiro valor è uma key
def convertDictList(data, direction = True):

    cols = getCols()

    if direction == True:
        temp = {}
        temp[data[0]] = {}
        #isto podia ser uma função porque è utilizado duas vezes no projeto, vamos ver
        for i in range(1, len(cols)):
            regs[cols[0]][columns[i]] = cols[i]
        data = temp
    else:
        temp = []
        keys = list(data.keys())
        values = list(data.values())
        temp = keys + values[0]
        data = temp

    return data

#Esqueleto de fução, acredito que seja presciso muda-la depois - D
# Procura a verão mais recente dos dados e depous devolve um diccionario só com os dados que cumprem o criterio
def filterProducts(cat):
    prods = readProducts()

    filteredDict = {}

    for prod in prods:
        if prods[prod]['categoria'] == cat:
            filteredDict[prod] = prods[prod]

    return filteredDict

def main():
    #print(filterProducts("Suplementos"))
    print(readProducts())

    codigo = input("code?")
    modifyProducts(codigo)



if __name__ == "__main__":
    main()
