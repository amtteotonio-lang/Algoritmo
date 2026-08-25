import buscas

lista = [27, 12, 54, 16, 32, 7, 29, 2, 98, 10]
chave = int(input("Digite um número para buscar na lista: "))
resultado = buscas.busca_sequencial(lista, chave)

if resultado != -1:
    print(f"O número {chave} está no índice {resultado}")
else:
    print(f"O número {chave} não está na lista")