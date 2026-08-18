total = 0
while True:
    try:
        valor = int(input("Digite um número inteiro: "))
    except ValueError:
        print("Entrada inválida.")
        continue
    if valor == 0:
        break
    total += valor
print(total)
