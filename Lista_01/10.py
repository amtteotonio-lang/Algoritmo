lista = []
for i in range (5):
    numero = int(input("Digite um número: "))
    lista.append(numero)
print('''===========================''')
print(f"Maior número: {max(lista)}")
print(f"Menor número: {min(lista)}")
print('''===========================''')