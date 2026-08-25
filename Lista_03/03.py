def busca_sequencial(lista, chave):
    for i in range (len(lista)):
        if lista[i] == chave:
            return i
    return -1