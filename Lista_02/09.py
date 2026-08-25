<<<<<<< HEAD
numeros = []
for i in range(5):
    num = int(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

print("Lista original:", numeros)
rem = int(input("Digite um número para remover: "))

if rem in numeros:
    numeros.remove(rem)
    print("Elemento removido com sucesso!")
else:
    print("O número não existe na lista.")

=======
numeros = []
for i in range(5):
    num = int(input(f"Digite o {i+1}º número: "))
    numeros.append(num)

print("Lista original:", numeros)
rem = int(input("Digite um número para remover: "))

if rem in numeros:
    numeros.remove(rem)
    print("Elemento removido com sucesso!")
else:
    print("O número não existe na lista.")

>>>>>>> 73f6b44966e78aba9307ef2e1d441aafce00eb4e
print("Lista final:", numeros)