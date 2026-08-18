numeros = []
for i in range(10):
    valor = float(input(f"Digite o {i+1}° número: "))
    numeros.append(valor)

soma = sum(numeros)
media = soma / len(numeros)

print(f"Soma = {soma}")
print(f"Média = {media}")
