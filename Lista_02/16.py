<<<<<<< HEAD
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

soma_total = 0

print("Matriz e Soma por Linha:")
for linha in matriz:
    soma_linha = 0
    for elemento in linha:
        print(f"{elemento:2d}", end=" ")
        soma_linha += elemento
        soma_total += elemento
    print(f"| Soma da linha: {soma_linha}")

=======
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

soma_total = 0

print("Matriz e Soma por Linha:")
for linha in matriz:
    soma_linha = 0
    for elemento in linha:
        print(f"{elemento:2d}", end=" ")
        soma_linha += elemento
        soma_total += elemento
    print(f"| Soma da linha: {soma_linha}")

>>>>>>> 73f6b44966e78aba9307ef2e1d441aafce00eb4e
print("Soma de todos os valores:", soma_total)