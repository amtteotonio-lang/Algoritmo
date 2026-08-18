valores = [15, 2, 89, 34, 1, 67, 23]
maior = valores[0]
menor = valores[0]

for num in valores:
    if num > maior:
        maior = num
    if num < menor:
        menor = num

print("Maior valor:", maior)
print("Menor valor:", menor)