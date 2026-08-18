notas = [7.5, 8.0, 6.0, 9.5, 5.5]
soma_notas = 0.0

for nota in notas:
    soma_notas += nota

media = soma_notas / len(notas)
print(f"Média das notas: {media:.2f}")