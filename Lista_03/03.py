import buscas

notas = [2, 5, 8, 9, 2, 10, 8, 4, 4, 6, 6, 6, 8, 8]
chave = int(input("Digite uma nota para buscar na lista: "))
resultado = buscas.busca_sequencial(notas, chave)
if resultado != -1:
    print(f"A nota {chave} está no índice {resultado} e se repete {notas.count(chave)} vezes")
else:
    print(f"A nota {chave} não está na lista")