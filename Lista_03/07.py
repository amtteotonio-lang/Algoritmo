import buscas
import random

lista = [random.randint(1, 100) for i in range(100)]
chave = int(input("Informe um número para buscar na lista: "))
resultado = buscas.busca_sequencial(lista, chave)
if resultado != -1:
    print(f"O número {chave} foi encontrado no índice {resultado}.")
else:
    print(f"O número {chave} não foi encontrado na lista.")