numeros = [2, 5, 2, 8, 5, 9, 2, 8, 10]
sem_repeticao = []

for num in numeros:
    if num not in sem_repeticao:
        sem_repeticao.append(num)

print("Sem repetições:", sem_repeticao)