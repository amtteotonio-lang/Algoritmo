import buscas

lista = [1, 46, 23, 97, 12, 4, 56, 34, 76, 346]
maior = 0
for i in range(len(lista)):
    if lista[i] > maior:
        maior = lista[i]
print(f"O maior número da lista é: {maior}")