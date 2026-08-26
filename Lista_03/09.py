import buscas

matriculas = [1753, 1754, 1755, 1756, 1757]
chave = int(input("Informe a matrícula do aluno para buscar: "))
resultado = buscas.busca_sequencial(matriculas, chave)
if resultado != -1:
    print("O aluno está matriculado.")
else:
    resposta = input("O aluno não está matriculado. Deseja matricular o aluno? (S/N): ")
    if resposta.lower() == "s":
        matriculas.append(matriculas[-1] + 1)  
        print("Aluno matriculado com sucesso.")
        print(f"A nova matrícula do aluno é: {matriculas[-1]}")
    else:
        input("Pressione Enter para encerrar o programa.")