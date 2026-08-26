import buscas

def validar_numero(lista, num):
    resultado = buscas.busca_sequencial(lista, num)
    if resultado != -1:
        return True
    else:
        return False

lista = [1, 46, 23, 97, 12, 4, 56, 34, 76, 346]
num = int(input("Informe um número para validar na lista: "))
resultado = validar_numero(lista, num)
print(resultado)
