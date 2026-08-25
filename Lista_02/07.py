<<<<<<< HEAD
numeros = []
for i in range(8):
    num = int(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

busca = int(input("Digite um número para pesquisar: "))
encontrado = False

for num in numeros:
    if num == busca:
        encontrado = True
        break

if encontrado:
    print(f"O número {busca} está na lista.")
else:
=======
numeros = []
for i in range(8):
    num = int(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

busca = int(input("Digite um número para pesquisar: "))
encontrado = False

for num in numeros:
    if num == busca:
        encontrado = True
        break

if encontrado:
    print(f"O número {busca} está na lista.")
else:
>>>>>>> 73f6b44966e78aba9307ef2e1d441aafce00eb4e
    print(f"O número {busca} NÃO está na lista.")