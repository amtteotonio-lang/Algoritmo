<<<<<<< HEAD
numeros = [12, 35, 1, 10, 34, 35, 25]

maior = None
segundo_maior = None

for num in numeros:
    if maior is None or num > maior:
        segundo_maior = maior
        maior = num
    elif num != maior and (segundo_maior is None or num > segundo_maior):
        segundo_maior = num

print("Maior valor:", maior)
=======
numeros = [12, 35, 1, 10, 34, 35, 25]

maior = None
segundo_maior = None

for num in numeros:
    if maior is None or num > maior:
        segundo_maior = maior
        maior = num
    elif num != maior and (segundo_maior is None or num > segundo_maior):
        segundo_maior = num

print("Maior valor:", maior)
>>>>>>> 73f6b44966e78aba9307ef2e1d441aafce00eb4e
print("Segundo maior valor distinto:", segundo_maior)