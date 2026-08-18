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

print("Lista final:", numeros)