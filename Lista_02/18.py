<<<<<<< HEAD
numeros = [2, 3, 2, 5, 3, 2]
contados = []

for num in numeros:
    if num not in contados:
        qtd = 0
        for x in numeros:
            if x == num:
                qtd += 1
        print(f"O valor {num} aparece {qtd} vez(es).")
=======
numeros = [2, 3, 2, 5, 3, 2]
contados = []

for num in numeros:
    if num not in contados:
        qtd = 0
        for x in numeros:
            if x == num:
                qtd += 1
        print(f"O valor {num} aparece {qtd} vez(es).")
>>>>>>> 73f6b44966e78aba9307ef2e1d441aafce00eb4e
        contados.append(num)