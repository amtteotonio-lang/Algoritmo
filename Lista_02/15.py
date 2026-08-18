alunos = ["Ana", "Bruno", "Carla", "Diego", "Elena"]
notas = [7.5, 5.0, 8.5, 4.0, 6.0]

for i in range(len(alunos)):
    situacao = "Aprovado" if notas[i] >= 6.0 else "Reprovado"
    print(f"Aluno: {alunos[i]:<7} | Nota: {notas[i]:<4} | Situação: {situacao}")